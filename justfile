# Business operations partner command center.
# Run `just` or `just help` to list recipes; see README.md for setup.

# List every recipe
help:
    @just --list --unsorted

# Check environment, data root, policy and tools
doctor:
    @python3 bin/doctor

# Check deployment requirements (fails outside sandbox-run)
doctor-sandbox:
    @python3 bin/doctor --require-sandbox

# Create the private data-root scaffold without overwriting files
init-data:
    @python3 bin/init-data

# Validate repository contracts, records, links, sources, actions and ledgers
check:
    @python3 bin/validate

# Run the offline deterministic test suite
test:
    @python3 -m unittest discover -s tests -v

# Lint a Markdown file: just lint-md <file>
lint-md file:
    @node scripts/lint-md.mjs {{quote(file)}}

# Rebuild the derived SQLite FTS5 search index
index:
    @python3 bin/index

# Search company records: just search "query"
search query:
    @python3 bin/search {{quote(query)}}

# Show data-root status, tasks and pending approvals
status:
    @python3 bin/status

# Create a record: just new hypothesis "Title"
new type title:
    @python3 bin/new-record {{quote(type)}} --title {{quote(title)}}

# Approve a pending Action Request interactively
approve id:
    @python3 bin/approve-action {{quote(id)}}

# Execute an approved Action Request through its configured adapter
execute id:
    @python3 bin/execute-action {{quote(id)}}

# Snapshot the private data root into local git
snapshot:
    @python3 bin/snapshot

# Validate a clean restore of the latest snapshot
restore-check:
    @python3 bin/restore-check

# Summarize finance actuals and runway from the data root
finance:
    @python3 bin/finance-summary

# Report model usage against the monthly budget
usage:
    @python3 bin/usage

# Summarize the first-paying-customer funnel
funnel:
    @python3 bin/funnel-report

# Run the policy-enforcing local model routing gateway
gateway:
    @python3 bin/model-gateway
