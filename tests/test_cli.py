import fcntl
import hashlib
import json
import os
import pty
import select
import shutil
import subprocess
import sys
import tempfile
import termios
import time
import unittest
import uuid
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "bin"))
import bizlib as B  # noqa: E402


class BusinessAgentCLITest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.data = Path(self.tmp.name) / "company-data"
        self.env = os.environ.copy()
        self.env["BIZ_DATA_DIR"] = str(self.data)
        self.env["BIZ_ACTOR"] = "founder-a"
        self.os_user = B.os_user()
        self.os_uid = B.os_uid()
        self.run_script("init-data")
        policy = self.policy()
        policy["approvers"] = [self.os_uid]
        self.write_policy(policy)
        dummy = {"version": "test", "command": [sys.executable, "-c", "print('{}')"], "verify_command": [sys.executable, "-c", "print('{}')"]}
        self.write_adapters({k: dict(dummy) for k in ("send_email", "publish", "purchase", "spend", "other_external")})

    def tearDown(self):
        self.tmp.cleanup()

    def run_cmd(self, script, *args, expect=0, input_text=None, env=None, python=False):
        env = env or self.env
        cmd = [sys.executable, str(REPO / "bin" / script), *args] if python else [str(REPO / "bin" / script), *args]
        # start_new_session detaches any controlling terminal so /dev/tty is unavailable here.
        result = subprocess.run(
            cmd, capture_output=True, text=True, env=env, input=input_text, start_new_session=True
        )
        if expect is not None:
            self.assertEqual(result.returncode, expect, f"cmd={cmd}\nstdout={result.stdout}\nstderr={result.stderr}")
        return result

    def run_script(self, script, *args, expect=0, input_text=None, env=None):
        return self.run_cmd(script, *args, expect=expect, input_text=input_text, env=env, python=True)

    def run_tty(self, script, *args, answer="yes\n", env=None, expect=0):
        env = env or self.env
        master, slave = pty.openpty()

        def setup_tty():
            os.setsid()
            fcntl.ioctl(0, termios.TIOCSCTTY, 0)

        cmd = [sys.executable, str(REPO / "bin" / script), *args]
        proc = subprocess.Popen(
            cmd, stdin=slave, stdout=slave, stderr=slave, env=env, preexec_fn=setup_tty, close_fds=True
        )
        os.close(slave)
        try:
            os.write(master, answer.encode())
        except OSError:
            pass
        chunks = []
        deadline = time.time() + 30
        while time.time() < deadline:
            ready, _, _ = select.select([master], [], [], 0.2)
            if ready:
                try:
                    chunk = os.read(master, 4096)
                except OSError:
                    break
                if not chunk:
                    break
                chunks.append(chunk)
            elif proc.poll() is not None:
                break
        rc = proc.wait(timeout=5)
        try:
            os.close(master)
        except OSError:
            pass
        text = b"".join(chunks).decode("utf-8", errors="replace")
        if expect is not None:
            self.assertEqual(rc, expect, f"tty cmd={cmd}\noutput={text}")
        return rc, text

    def new_record(self, rtype, title, *extra, env=None):
        result = self.run_script("new-record", rtype, "--title", title, *extra, env=env)
        payload = json.loads(result.stdout.strip().splitlines()[-1])
        return payload["id"], Path(payload["path"])

    def policy(self):
        return json.loads((self.data / "config" / "policy.json").read_text(encoding="utf-8"))

    def write_policy(self, policy):
        (self.data / "config" / "policy.json").write_text(json.dumps(policy, indent=2), encoding="utf-8")

    def adapters(self):
        return json.loads((self.data / "config" / "adapters.json").read_text(encoding="utf-8"))

    def write_adapters(self, actions):
        path = self.data / "config" / "adapters.json"
        path.write_text(json.dumps({"version": 1, "actions": actions}, indent=2), encoding="utf-8")

    def set_adapter(self, kind, adapter):
        cfg = self.adapters()
        cfg.setdefault("actions", {})[kind] = adapter
        (self.data / "config" / "adapters.json").write_text(json.dumps(cfg, indent=2), encoding="utf-8")

    def test_init_data_idempotent_and_validate(self):
        self.run_script("doctor", "--quiet")
        self.run_script("validate")
        company = self.data / "profile" / "company.md"
        company.write_text("# Company profile\n\nCustom founder edit.\n", encoding="utf-8")
        self.run_script("init-data")
        self.assertIn("Custom founder edit.", company.read_text(encoding="utf-8"))
        self.run_script("validate")

    def test_empty_approvers_fails_doctor_and_validate(self):
        policy = self.policy()
        policy["approvers"] = []
        self.write_policy(policy)
        doctor = self.run_script("doctor", "--quiet", expect=1)
        self.assertIn("approvers", doctor.stdout + doctor.stderr)
        failed = self.run_script("validate", expect=1)
        self.assertIn("no approvers", failed.stdout + failed.stderr)

    def test_new_record_ids_links_and_validation(self):
        rid1, path1 = self.new_record("hypothesis", "SMBs want shift automation")
        self.assertEqual(rid1, "H-0001")
        rid2, _ = self.new_record("hypothesis", "Managers will pay for coverage")
        self.assertEqual(rid2, "H-0002")
        did, _ = self.new_record("decision", "Focus on independent restaurants")
        self.assertRegex(did, r"^D-\d{4}-001$")
        self.run_script("validate")

        with path1.open("a", encoding="utf-8") as fh:
            fh.write("\nSee [broken](../missing-record.md).\n")
        failed = self.run_script("validate", expect=1)
        self.assertIn("broken link", failed.stdout + failed.stderr)

    def test_record_reference_validation_and_archive_ids(self):
        _, contact = self.new_record("contact", "Dana Owner", "--field", "account=A-9999")
        failed = self.run_script("validate", expect=1)
        self.assertIn("missing record A-9999", failed.stdout + failed.stderr)
        text = contact.read_text(encoding="utf-8").replace("account: A-9999", 'account: ""')
        contact.write_text(text, encoding="utf-8")
        self.run_script("validate")

        rid, path = self.new_record("hypothesis", "Archived hypothesis")
        archive = self.data / "archive" / "2026"
        archive.mkdir(parents=True, exist_ok=True)
        shutil.move(str(path), str(archive / path.name))
        rid2, _ = self.new_record("hypothesis", "After archived hypothesis")
        self.assertEqual(rid, "H-0001")
        self.assertEqual(rid2, "H-0002")
        self.run_script("validate")

    def test_index_and_search_rebuild_when_stale(self):
        _, path = self.new_record("hypothesis", "Forecast demand", "--body", "Unique zebra signal in the body.")
        self.run_script("index")
        found = self.run_script("search", "zebra", expect=0)
        self.assertIn(path.relative_to(self.data).as_posix(), found.stdout)
        index = self.data / ".cache" / "index.sqlite"
        index.unlink()
        found_again = self.run_script("search", "zebra", expect=0)
        self.assertIn("zebra", found_again.stdout.lower())
        self.assertTrue(index.is_file())
        time.sleep(0.02)
        self.new_record("hypothesis", "Fresh record", "--body", "A brand new quokka phrase.")
        stale_found = self.run_script("search", "quokka", expect=0)
        self.assertIn("quokka", stale_found.stdout.lower())

    def test_ledger_append_and_corruption_detection(self):
        first = self.run_script(
            "append-ledger", "corrections", "--json", '{"note": "Founders prefer weekly reviews"}'
        )
        self.assertIn("seq=1", first.stdout)
        second = self.run_script("append-ledger", "corrections", "--json", '{"note": "Second correction"}')
        self.assertIn("seq=2", second.stdout)
        audit = self.run_script("append-ledger", "audit", "--json", '{"event": "record_changed", "id": "H-0001"}')
        self.assertIn("seq=", audit.stdout)
        audit_line = json.loads((self.data / "log" / "audit.jsonl").read_text(encoding="utf-8").splitlines()[-1])
        events = [json.loads(line)["event"] for line in (self.data / "log" / "audit.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertIn("manual:record_changed", events)
        self.assertTrue(any(event == "init_data" for event in events))
        self.run_script("validate")
        ledger = self.data / "log" / "corrections.jsonl"
        with ledger.open("a", encoding="utf-8") as fh:
            fh.write("{torn json\n")
        failed = self.run_script("validate", expect=1)
        self.assertIn("invalid JSON", failed.stdout + failed.stderr)

    def test_source_citation_binary_and_tamper_detection(self):
        sample = Path(self.tmp.name) / "source.html"
        sample.write_text(
            "<html><head><title>Canada Revenue Agency - GST/HST</title></head><body>Official page.</body></html>",
            encoding="utf-8",
        )
        fetched = self.run_script(
            "fetch-source", "https://www.canada.ca/en/revenue-agency/example.html", "--from-file", str(sample)
        )
        sid = fetched.stdout.strip().split()[0]
        self.assertRegex(sid, r"^S-[0-9a-f]{8}$")
        note_id, note_path = self.new_record(
            "research-note", "GST/HST registration check", "--body", f"Finding from official source [{sid}]."
        )
        self.assertEqual(note_id, "N-0001")
        self.run_script("cite-check", str(note_path))
        self.run_script("validate")

        missing_cite_note = self.new_record(
            "research-note", "Unsourced claim", "--body", "A claim citing a fake source [S-deadbeef]."
        )[1]
        failed = self.run_script("validate", expect=1)
        self.assertIn("unresolved or invalid citation [S-deadbeef]", failed.stdout + failed.stderr)
        failed_cite = self.run_script("cite-check", str(missing_cite_note), expect=1)
        self.assertIn("missing source metadata", failed_cite.stdout + failed_cite.stderr)
        missing_cite_note.unlink()

        body_file = self.data / "knowledge" / "sources" / f"{sid}.body"
        original = body_file.read_bytes()
        body_file.write_bytes(b"Tampered content.")
        failed = self.run_script("cite-check", str(note_path), expect=1)
        self.assertIn("hash mismatch", failed.stdout + failed.stderr)
        failed_validate = self.run_script("validate", expect=1)
        self.assertIn("hash mismatch", failed_validate.stdout + failed_validate.stderr)
        body_file.write_bytes(original)

        binary = Path(self.tmp.name) / "sample.pdf"
        payload = b"%PDF-1.4\x00\xff\xfe binary bytes \x80"
        binary.write_bytes(payload)
        fetched_bin = self.run_script(
            "fetch-source", "https://example.ca/doc.pdf", "--from-file", str(binary), "--content-type", "application/pdf"
        )
        bin_id = fetched_bin.stdout.strip().split()[0]
        stored = self.data / "knowledge" / "sources" / f"{bin_id}.body"
        self.assertEqual(stored.read_bytes(), payload)
        meta = json.loads((self.data / "knowledge" / "sources" / f"{bin_id}.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["sha256"], hashlib.sha256(payload).hexdigest())
        self.assertFalse(meta["truncated"])

    def test_action_requires_tty_approval_and_verified_adapter(self):
        account_id, _ = self.new_record("account", "Acme Diner")
        contact_id, _ = self.new_record(
            "contact", "Dana",
            "--field", f"account={account_id}",
            "--field", "email=buyer@example.com",
            "--field", "consent_basis=existing business relationship",
        )
        content = "Hello, would you have 15 minutes?\rHIDDEN\n" + ("Long line content. " * 120) + "ENDMARKER"
        outbox = Path(self.tmp.name) / "outbox.txt"
        adapter = Path(self.tmp.name) / "adapter.py"
        verify = Path(self.tmp.name) / "verify.py"
        adapter.write_text(
            "import json, sys\n"
            "a = json.load(open(sys.argv[1], encoding='utf-8'))\n"
            f"open({str(outbox)!r}, 'w', encoding='utf-8').write(a['content'])\n"
            "print(json.dumps({'verified': True, 'external_id': 'ext-12345'}))\n",
            encoding="utf-8",
        )
        verify.write_text(
            "import json, sys\n"
            "from pathlib import Path\n"
            "receipt = json.load(open(sys.argv[1], encoding='utf-8'))\n"
            f"ok = Path({str(outbox)!r}).is_file()\n"
            "print(json.dumps({'verified': ok, 'external_id': receipt.get('external_id') if ok else ''}))\n",
            encoding="utf-8",
        )
        self.set_adapter("send_email", {
            "version": "1",
            "command": [sys.executable, str(adapter), "{action_file}"],
            "verify_command": [sys.executable, str(verify), "{receipt_file}"],
            "timeout_seconds": 30,
        })
        proposed = self.run_script(
            "propose-action",
            "--kind", "send_email",
            "--summary", "Intro to prospect",
            "--target", "buyer@example.com",
            "--content", content,
            "--contact", contact_id,
        )
        aid = proposed.stdout.split()[0]
        self.assertEqual(aid, "AR-0001")
        self.run_script("validate")
        self.run_script("execute-action", aid, expect=1)

        piped = self.run_script("approve-action", aid, input_text="yes\n", expect=2)
        self.assertIn("interactive terminal", piped.stderr)
        self.assertTrue((self.data / "actions" / "pending" / f"{aid}.json").is_file())

        policy = self.policy()
        policy["approvers"] = ["someone-else"]
        self.write_policy(policy)
        self.run_tty("approve-action", aid, expect=2)
        policy["approvers"] = [self.os_uid]
        self.write_policy(policy)

        rc, output = self.run_tty("approve-action", aid, answer="yes\n", expect=0)
        self.assertIn("ENDMARKER", output)
        self.assertIn("\\x0d", output)
        self.assertIn("Adapter sha:", output)
        self.assertTrue((self.data / "actions" / "approved" / f"{aid}.json").is_file())

        rc, declined = self.run_tty("approve-action", aid, answer="yes\n", expect=1)
        self.assertIn("No pending action", declined)

        executed = self.run_script("execute-action", aid)
        self.assertIn("Executed", executed.stdout)
        self.assertEqual(outbox.read_bytes().decode("utf-8"), content)
        executed_path = self.data / "actions" / "executed" / f"{aid}.json"
        self.assertTrue(executed_path.is_file())
        executed_action = json.loads(executed_path.read_text(encoding="utf-8"))
        self.assertEqual(executed_action["receipt"]["adapter_kind"], "send_email")
        self.assertEqual(executed_action["receipt"]["external_id"], "ext-12345")
        self.assertEqual(executed_action["receipt"]["adapter_sha256"], executed_action["adapter_sha256"])
        self.assertTrue(executed_action["receipt"]["verification"]["verified"])
        self.assertNotIn("command", executed_action["receipt"])
        self.run_script("validate")

        tampered = self.run_script(
            "propose-action",
            "--kind", "publish",
            "--summary", "Publish note",
            "--content", "Original copy",
        )
        aid2 = tampered.stdout.split()[0]
        pending_path = self.data / "actions" / "pending" / f"{aid2}.json"
        action = json.loads(pending_path.read_text(encoding="utf-8"))
        action["content"] = "Changed copy"
        pending_path.write_text(json.dumps(action, indent=2), encoding="utf-8")
        failed = self.run_script("validate", expect=1)
        self.assertIn("digest does not match content", failed.stdout + failed.stderr)
        rc, output = self.run_tty("approve-action", aid2, answer="yes\n", expect=1)
        self.assertIn("Digest mismatch", output)

    def test_adapter_failure_is_audited_and_action_stays_approved(self):
        self.set_adapter("publish", {
            "version": "bad",
            "command": ["/nonexistent/adapter-binary"],
            "verify_command": [sys.executable, "-c", "print('{}')"],
        })
        proposed = self.run_script(
            "propose-action", "--kind", "publish", "--summary", "Publish note", "--content", "Copy"
        )
        aid = proposed.stdout.split()[0]
        self.run_tty("approve-action", aid, answer="yes\n", expect=0)
        failed = self.run_script("execute-action", aid, expect=1)
        self.assertIn("could not start", failed.stderr)
        approved_path = self.data / "actions" / "approved" / f"{aid}.json"
        self.assertTrue(approved_path.is_file())
        action = json.loads(approved_path.read_text(encoding="utf-8"))
        self.assertNotIn("execution_state", action)
        audit = (self.data / "log" / "audit.jsonl").read_text(encoding="utf-8")
        self.assertIn("action_execution_failed", audit)
        self.run_script("validate")

    def test_action_contact_do_not_contact_guard(self):
        self.new_record("account", "Acme Diner")
        _, contact = self.new_record("contact", "Dana", "--field", "account=A-0001", "--field", "do_not_contact=true")
        refused = self.run_script(
            "propose-action",
            "--kind", "send_email",
            "--summary", "Intro",
            "--target", "dana@example.com",
            "--content", "Hello",
            "--contact", "C-0001",
            expect=1,
        )
        self.assertIn("do_not_contact", refused.stderr)

    def test_action_requires_contact_consent_and_matching_target(self):
        account_id, _ = self.new_record("account", "Acme Diner")
        no_consent, _ = self.new_record(
            "contact", "No Consent",
            "--field", f"account={account_id}",
            "--field", "email=no@example.com",
        )
        refused = self.run_script(
            "propose-action", "--kind", "send_email", "--summary", "Intro",
            "--target", "no@example.com", "--content", "Hello", "--contact", no_consent, expect=1,
        )
        self.assertIn("consent_basis", refused.stderr)
        contact_id, _ = self.new_record(
            "contact", "Consent",
            "--field", f"account={account_id}",
            "--field", "email=ok@example.com",
            "--field", "consent_basis=existing relationship",
        )
        refused_target = self.run_script(
            "propose-action", "--kind", "send_email", "--summary", "Intro",
            "--target", "other@example.com", "--content", "Hello", "--contact", contact_id, expect=1,
        )
        self.assertIn("does not match", refused_target.stderr)
        no_contact = self.run_script(
            "propose-action", "--kind", "send_email", "--summary", "Intro",
            "--target", "ok@example.com", "--content", "Hello", expect=2,
        )
        self.assertIn("requires --contact", no_contact.stderr)

    def test_os_identity_ignores_environment_spoofing(self):
        proposed = self.run_script(
            "propose-action", "--kind", "publish", "--summary", "Post", "--content", "Body"
        )
        aid = proposed.stdout.split()[0]
        policy = self.policy()
        policy["approvers"] = ["someone-else"]
        self.write_policy(policy)
        spoofed_env = dict(self.env, USER="someone-else", LOGNAME="someone-else")
        rc, output = self.run_tty("approve-action", aid, env=spoofed_env, expect=2)
        self.assertIn(str(self.os_uid), output)
        policy["approvers"] = [self.os_uid]
        self.write_policy(policy)
        self.run_tty("approve-action", aid, env=spoofed_env, expect=0)
        approved = json.loads((self.data / "actions" / "approved" / f"{aid}.json").read_text(encoding="utf-8"))
        self.assertEqual(approved["approvals"][0]["approver"], self.os_user)
        self.assertEqual(approved["approvals"][0]["approver_uid"], self.os_uid)

    def test_action_adapter_and_contact_binding_rechecked(self):
        account_id, _ = self.new_record("account", "Acme Diner")
        contact_id, contact_path = self.new_record(
            "contact", "Dana",
            "--field", f"account={account_id}",
            "--field", "email=buyer@example.com",
            "--field", "consent_basis=existing business relationship",
        )
        outbox = Path(self.tmp.name) / "outbox.txt"
        adapter = Path(self.tmp.name) / "adapter.py"
        verify = Path(self.tmp.name) / "verify.py"
        adapter.write_text(
            "import json, sys\n"
            "a = json.load(open(sys.argv[1], encoding='utf-8'))\n"
            f"open({str(outbox)!r}, 'w', encoding='utf-8').write(a['content'])\n"
            "print(json.dumps({'verified': True, 'external_id': 'ext-bind'}))\n",
            encoding="utf-8",
        )
        verify.write_text(
            "import json, sys\n"
            "receipt = json.load(open(sys.argv[1], encoding='utf-8'))\n"
            "print(json.dumps({'verified': True, 'external_id': receipt.get('external_id')}))\n",
            encoding="utf-8",
        )
        adapter_cfg = {
            "version": "1",
            "command": [sys.executable, str(adapter), "{action_file}"],
            "verify_command": [sys.executable, str(verify), "{receipt_file}"],
            "timeout_seconds": 30,
        }
        self.set_adapter("send_email", adapter_cfg)
        proposed = self.run_script(
            "propose-action", "--kind", "send_email", "--summary", "Intro",
            "--target", "buyer@example.com", "--content", "Hello Dana",
            "--contact", contact_id,
        )
        aid = proposed.stdout.split()[0]
        self.set_adapter("send_email", {**adapter_cfg, "version": "2"})
        rc, output = self.run_tty("approve-action", aid, expect=1)
        self.assertIn("Adapter configuration changed", output)
        self.set_adapter("send_email", adapter_cfg)
        remarks = contact_path.read_text(encoding="utf-8")
        contact_path.write_text(remarks.replace("do_not_contact: false", "do_not_contact: true"), encoding="utf-8")
        rc, output = self.run_tty("approve-action", aid, expect=1)
        self.assertIn("do_not_contact", output)
        contact_path.write_text(remarks, encoding="utf-8")
        self.run_tty("approve-action", aid, expect=0)
        contact_path.write_text(remarks.replace("do_not_contact: false", "do_not_contact: true"), encoding="utf-8")
        failed = self.run_script("execute-action", aid, expect=1)
        self.assertIn("do_not_contact", failed.stderr)
        contact_path.write_text(remarks, encoding="utf-8")
        self.set_adapter("send_email", {**adapter_cfg, "version": "2"})
        failed = self.run_script("execute-action", aid, expect=1)
        self.assertIn("Adapter configuration changed", failed.stderr)
        self.set_adapter("send_email", adapter_cfg)
        executed = self.run_script("execute-action", aid)
        self.assertIn("Executed", executed.stdout)
        self.assertEqual(outbox.read_text(encoding="utf-8"), "Hello Dana")
        self.run_script("validate")

    def test_execution_uncertain_blocks_retry(self):
        account_id, _ = self.new_record("account", "Acme Diner")
        contact_id, _ = self.new_record(
            "contact", "Dana",
            "--field", f"account={account_id}",
            "--field", "email=buyer@example.com",
            "--field", "consent_basis=existing business relationship",
        )
        outbox = Path(self.tmp.name) / "outbox.txt"
        adapter = Path(self.tmp.name) / "adapter_fail.py"
        adapter.write_text(
            "import json, sys\n"
            "a = json.load(open(sys.argv[1], encoding='utf-8'))\n"
            f"with open({str(outbox)!r}, 'a', encoding='utf-8') as fh:\n"
            "    fh.write(a['content'] + '\\n')\n"
            "sys.exit(1)\n",
            encoding="utf-8",
        )
        self.set_adapter("send_email", {
            "version": "1",
            "command": [sys.executable, str(adapter), "{action_file}"],
            "verify_command": [sys.executable, "-c", "print('{}')"],
        })
        aid = self.run_script(
            "propose-action", "--kind", "send_email", "--summary", "Intro",
            "--target", "buyer@example.com", "--content", "SENT", "--contact", contact_id,
        ).stdout.split()[0]
        self.run_tty("approve-action", aid, answer="yes\n", expect=0)
        failed = self.run_script("execute-action", aid, expect=1)
        self.assertIn("uncertain", failed.stderr)
        approved_path = self.data / "actions" / "approved" / f"{aid}.json"
        action = json.loads(approved_path.read_text(encoding="utf-8"))
        self.assertEqual(action["execution_state"], "uncertain")
        self.assertEqual(outbox.read_text(encoding="utf-8"), "SENT\n")
        again = self.run_script("execute-action", aid, expect=2)
        self.assertIn("uncertain", again.stderr)
        self.assertEqual(outbox.read_text(encoding="utf-8"), "SENT\n")
        audit = (self.data / "log" / "audit.jsonl").read_text(encoding="utf-8")
        self.assertIn("action_execution_unverified", audit)
        self.run_script("validate")

    def test_verification_failure_blocks_execution(self):
        account_id, _ = self.new_record("account", "Acme Diner")
        contact_id, _ = self.new_record(
            "contact", "Dana",
            "--field", f"account={account_id}",
            "--field", "email=buyer@example.com",
            "--field", "consent_basis=existing business relationship",
        )
        outbox = Path(self.tmp.name) / "outbox.txt"
        adapter = Path(self.tmp.name) / "adapter_ok.py"
        adapter.write_text(
            "import json, sys\n"
            "a = json.load(open(sys.argv[1], encoding='utf-8'))\n"
            f"open({str(outbox)!r}, 'w', encoding='utf-8').write(a['content'])\n"
            "print(json.dumps({'verified': True, 'external_id': 'ext-verify'}))\n",
            encoding="utf-8",
        )
        verify = Path(self.tmp.name) / "verify_fail.py"
        verify.write_text(
            "import json, sys\n"
            "receipt = json.load(open(sys.argv[1], encoding='utf-8'))\n"
            "print(json.dumps({'verified': False, 'external_id': receipt.get('external_id')}))\n",
            encoding="utf-8",
        )
        self.set_adapter("send_email", {
            "version": "1",
            "command": [sys.executable, str(adapter), "{action_file}"],
            "verify_command": [sys.executable, str(verify), "{receipt_file}"],
        })
        aid = self.run_script(
            "propose-action", "--kind", "send_email", "--summary", "Intro",
            "--target", "buyer@example.com", "--content", "Hello", "--contact", contact_id,
        ).stdout.split()[0]
        self.run_tty("approve-action", aid, answer="yes\n", expect=0)
        failed = self.run_script("execute-action", aid, expect=1)
        self.assertIn("Verification did not confirm", failed.stderr)
        approved_path = self.data / "actions" / "approved" / f"{aid}.json"
        action = json.loads(approved_path.read_text(encoding="utf-8"))
        self.assertEqual(action["execution_state"], "uncertain")
        self.assertEqual(outbox.read_text(encoding="utf-8"), "Hello")
        again = self.run_script("execute-action", aid, expect=2)
        self.assertIn("uncertain", again.stderr)
        self.run_script("validate")

    def test_sandbox_run_blocks_config_write_and_approval(self):
        printed = self.run_script("sandbox-run", "--print-command", "--", sys.executable, "-c", "print(1)")
        self.assertIn("--unshare-all", printed.stdout)
        self.assertIn("BIZ_SANDBOXED", printed.stdout)
        self.assertIn("config", printed.stdout)
        env = dict(self.env, BIZ_SANDBOXED="1")
        refused = self.run_script("approve-action", "AR-0001", env=env, expect=2)
        self.assertIn("outside the agent sandbox", refused.stderr)
        code = (
            "import os, pathlib\n"
            "print(os.environ.get('BIZ_SANDBOXED'))\n"
            "p = pathlib.Path(os.environ['BIZ_DATA_DIR']) / 'config' / 'probe'\n"
            "try:\n    p.write_text('x')\n    print('WROTE')\n"
            "except OSError:\n    print('DENIED')\n"
        )
        result = self.run_script("sandbox-run", "--", sys.executable, "-c", code, expect=None)
        if result.returncode != 0:
            self.skipTest("bwrap unavailable in this test environment")
        self.assertEqual(result.stdout.strip().splitlines(), ["1", "DENIED"])

    def test_model_gateway_routing_policy(self):
        env = dict(
            self.env,
            BIZ_GATEWAY_REMOTE_URL="https://api.example.com",
            BIZ_GATEWAY_LOCAL_URL="http://127.0.0.1:11434",
        )
        public = json.loads(self.run_script("model-gateway", "--check", "public", env=env).stdout)
        self.assertEqual(public["route"], "remote")
        confidential = json.loads(self.run_script("model-gateway", "--check", "confidential", env=env).stdout)
        self.assertEqual(confidential["route"], "local")
        restricted = json.loads(self.run_script("model-gateway", "--check", "restricted", env=env).stdout)
        self.assertEqual(restricted["route"], "local")
        bad_local = dict(env, BIZ_GATEWAY_LOCAL_URL="http://10.0.0.5:11434")
        denied = json.loads(
            self.run_script("model-gateway", "--check", "restricted", env=bad_local, expect=3).stdout
        )
        self.assertFalse(denied["allowed"])
        unknown = json.loads(
            self.run_script("model-gateway", "--check", "secret", env=env, expect=3).stdout
        )
        self.assertFalse(unknown["allowed"])

    def test_funnel_report(self):
        account_id, _ = self.new_record("account", "Acme Diner", "--status", "qualified")
        contact_id, _ = self.new_record(
            "contact", "Dana",
            "--field", f"account={account_id}",
            "--field", "email=dana@example.com",
            "--field", "consent_basis=existing business relationship",
        )
        opportunity_id, _ = self.new_record(
            "opportunity", "Paid pilot", "--status", "qualified",
            "--field", f"account={account_id}",
            "--field", f"contact={contact_id}",
            "--field", "value_cad=1200",
            "--field", "evidence=Manager spends six hours weekly scheduling",
        )
        self.new_record(
            "interview", "Discovery call", "--status", "completed",
            "--field", f"account={account_id}", "--field", f"contact={contact_id}",
        )
        self.new_record(
            "pilot", "Acme paid pilot", "--status", "paid",
            "--field", f"account={account_id}",
            "--field", f"contact={contact_id}",
            "--field", f"opportunity={opportunity_id}",
            "--field", "price_cad=800",
            "--field", "payment_status=paid",
        )
        self.run_script("validate")
        payload = json.loads(self.run_script("funnel-report", "--json").stdout)
        self.assertEqual(payload["funnel"]["paid_pilots"], 1)
        self.assertEqual(payload["funnel"]["interviews_completed"], 1)
        self.assertEqual(payload["pilot_offer_value_cad"], 800.0)
        self.assertEqual(payload["opportunities_by_stage"]["qualified"], 1)
        self.assertEqual(payload["opportunities_with_evidence"], 1)

    def test_usage_default_month_and_all(self):
        self.run_script(
            "append-ledger", "usage", "--json",
            json.dumps({"ts": "2025-01-15T00:00:00Z", "model": "old-model", "input_tokens": 10, "output_tokens": 5, "cost_cad": 1.0}),
        )
        self.run_script(
            "append-ledger", "usage", "--json",
            json.dumps({"model": "new-model", "input_tokens": 100, "output_tokens": 20, "cost_cad": 0.5}),
        )
        default = json.loads(self.run_script("usage", "--json").stdout)
        self.assertEqual(default["month"], B.utc_now()[:7])
        self.assertIn("new-model", default["by_model"])
        self.assertNotIn("old-model", default["by_model"])
        old = json.loads(self.run_script("usage", "--month", "2025-01", "--json").stdout)
        self.assertIn("old-model", old["by_model"])
        self.assertNotIn("new-model", old["by_model"])
        all_time = json.loads(self.run_script("usage", "--all", "--json").stdout)
        self.assertEqual(all_time["month"], "all")
        self.assertIsNone(all_time["over_budget"])
        self.assertAlmostEqual(all_time["total_cost_cad"], 1.5)

    def test_two_person_spend_and_purchase_threshold(self):
        policy = self.policy()
        policy["approvers"] = [self.os_uid, "founder-b"]
        policy["two_person_above_cad"] = 100
        self.write_policy(policy)
        self.assertEqual(B.required_approvals({"kind": "purchase", "amount_cad": 250}, policy), 2)
        self.assertEqual(B.required_approvals({"kind": "send_email", "amount_cad": None}, policy), 1)
        proposed = self.run_script(
            "propose-action",
            "--kind", "purchase",
            "--summary", "Buy design tool",
            "--target", "vendor",
            "--content", "Annual subscription",
            "--amount-cad", "250",
        )
        aid = proposed.stdout.split()[0]
        rc, output = self.run_tty("approve-action", aid, answer="yes\n", expect=0)
        self.assertIn("1 of 2", output)
        pending_path = self.data / "actions" / "pending" / f"{aid}.json"
        self.assertTrue(pending_path.is_file())
        action = json.loads(pending_path.read_text(encoding="utf-8"))
        action["approvals"].append({"approver": "founder-b", "at": B.utc_now(), "digest": action["digest"]})
        action["status"] = "approved"
        approved_path = self.data / "actions" / "approved" / f"{aid}.json"
        approved_path.write_text(json.dumps(action, indent=2), encoding="utf-8")
        pending_path.unlink()
        self.run_script("validate")

        one_approval = dict(action)
        one_approval["approvals"] = action["approvals"][:1]
        approved_path.write_text(json.dumps(one_approval, indent=2), encoding="utf-8")
        failed = self.run_script("validate", expect=1)
        self.assertIn("needs 2 distinct approver", failed.stdout + failed.stderr)

    def test_snapshot_validates_and_restore_check(self):
        self.new_record("hypothesis", "Willingness to pay")
        snap = self.run_script("snapshot", "--tag", "test")
        self.assertIn("Snapshot", snap.stdout)
        self.run_script("snapshot", "--tag", "audit")
        restored = self.run_script("restore-check")
        self.assertIn("OK: restored", restored.stdout)

        copy_dir = Path(self.tmp.name) / "restored-copy"
        shutil.copytree(self.data, copy_dir, ignore=shutil.ignore_patterns(".git", ".cache", ".locks", "secrets", "local"))
        self.run_script("restore-check", "--dir", str(copy_dir))

        with (self.data / "log" / "corrections.jsonl").open("a", encoding="utf-8") as fh:
            fh.write("{torn json\n")
        refused = self.run_script("snapshot", "--tag", "bad", expect=1)
        self.assertIn("validation failed", refused.stderr)

    def test_finance_summary_and_journal(self):
        actuals = self.data / "finance" / "actuals" / "2026-12.csv"
        actuals.write_text(
            "date,category,amount_cad\n2026-12-01,revenue,1000\n2026-12-05,software,-150\n2026-12-10,contractor,-250\n",
            encoding="utf-8",
        )
        assumptions = self.data / "finance" / "assumptions" / "base.json"
        assumptions.write_text(
            json.dumps({"monthly_burn_cad": 200, "starting_cash_cad": 2000}), encoding="utf-8"
        )
        result = self.run_script("finance-summary", "--json")
        payload = json.loads(result.stdout)
        self.assertEqual(payload["income_cad"], 1000.0)
        self.assertEqual(payload["expenses_cad"], 400.0)
        self.assertEqual(payload["net_cad"], 600.0)
        self.assertEqual(payload["runway_months"], 10.0)
        self.run_script("journal", "finance", "check", "complete")
        journals = list((self.data / "log" / "journal").glob("*.md"))
        self.assertEqual(len(journals), 1)
        self.assertIn("finance check complete", journals[0].read_text(encoding="utf-8"))

    def test_promote_capability_requires_approved_proposal_and_tty(self):
        name = f"test-cap-{uuid.uuid4().hex[:8]}"
        staging = REPO / "skills" / "_staging" / name
        active = REPO / "skills" / name
        archive_dir = REPO / "skills" / "_archive"

        def cleanup():
            for path in (staging, active):
                if path.exists():
                    shutil.rmtree(path)
            if archive_dir.is_dir():
                for item in archive_dir.glob(f"{name}-*"):
                    shutil.rmtree(item)

        self.addCleanup(cleanup)

        def stage(description):
            if staging.exists():
                shutil.rmtree(staging)
            staging.mkdir(parents=True)
            skill_file = staging / "SKILL.md"
            skill_file.write_text(f"---\nname: {name}\ndescription: {description}\n---\n\n# Test\n", encoding="utf-8")
            digest = hashlib.sha256(skill_file.read_bytes()).hexdigest()
            proposal_id, proposal_path = self.new_record("proposal", f"Add {name}")
            text = proposal_path.read_text(encoding="utf-8")
            text = text.replace("\nstatus: draft\n", "\nstatus: approved\n")
            text += f"\n\nskill_sha256: {digest}\n"
            proposal_path.write_text(text, encoding="utf-8")
            return proposal_id, proposal_path, digest

        pid, _, _ = stage("Test capability")
        non_approver_policy = self.policy()
        non_approver_policy["approvers"] = ["someone-else"]
        self.write_policy(non_approver_policy)
        self.run_tty("promote-capability", name, "--proposal", pid, expect=2)
        policy = self.policy()
        policy["approvers"] = [self.os_uid]
        self.write_policy(policy)

        self.run_script("promote-capability", name, "--proposal", pid, expect=2)
        rc, output = self.run_tty("promote-capability", name, "--proposal", pid, answer="yes\n", expect=0)
        self.assertIn("Promoted", output)
        self.assertTrue((active / "SKILL.md").is_file())
        self.assertIn(f"proposal: {pid}", (active / "VERSION").read_text(encoding="utf-8"))

        pid2, proposal2, _ = stage("Test capability v2")
        attempt = proposal2  # keep reference
        rc, output = self.run_tty("promote-capability", name, "--proposal", pid2, answer="yes\n", expect=1)
        self.assertIn("already exists", output)
        rc, output = self.run_tty("promote-capability", name, "--proposal", pid2, "--replace", answer="yes\n", expect=0)
        self.assertIn("Test capability v2", (active / "SKILL.md").read_text(encoding="utf-8"))
        self.assertTrue(list(archive_dir.glob(f"{name}-*")))
        self.run_script("validate")

        # A rejected/unapproved proposal cannot be used even with TTY.
        pid3, proposal3, _ = stage("Test capability v3")
        proposal3.write_text(proposal3.read_text(encoding="utf-8").replace("status: approved", "status: draft"), encoding="utf-8")
        rc, output = self.run_tty("promote-capability", name, "--proposal", pid3, "--replace", answer="yes\n", expect=1)
        self.assertIn("status approved", output)

    def test_usage_report(self):
        for _ in range(2):
            self.run_script(
                "append-ledger", "usage", "--json",
                json.dumps({"model": "mid-model", "input_tokens": 1000, "output_tokens": 200, "cost_cad": 0.5}),
            )
        report = self.run_script("usage", "--json")
        payload = json.loads(report.stdout)
        self.assertEqual(payload["by_model"]["mid-model"]["calls"], 2)
        self.assertEqual(payload["by_model"]["mid-model"]["input_tokens"], 2000)
        self.assertEqual(payload["total_cost_cad"], 1.0)
        self.assertFalse(payload["over_budget"])

    def test_doctor_and_init_check_without_data_root(self):
        env = dict(self.env, BIZ_DATA_DIR=str(Path(self.tmp.name) / "missing"))
        doctor = self.run_script("doctor", "--quiet", env=env, expect=1)
        self.assertIn("data root missing", doctor.stdout + doctor.stderr)
        check = self.run_script("init-check", env=env, expect=2)
        self.assertIn("data root missing", check.stderr)
        hook = self.run_script("init-check", "--hook", env=env, expect=0, input_text='{"source":"startup"}')
        payload = json.loads(hook.stdout)
        self.assertIn("systemMessage", payload)

    def test_status_after_records_actions_and_journal(self):
        self.new_record("opportunity", "Pilot with restaurant chain")
        self.run_script("propose-action", "--kind", "publish", "--summary", "Draft post", "--content", "Body")
        self.run_script("journal", "proposed publish draft")
        status = self.run_script("status")
        self.assertIn("Pending actions: AR-0001", status.stdout)
        self.assertIn("Latest journal:", status.stdout)


if __name__ == "__main__":
    unittest.main()
