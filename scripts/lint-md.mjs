#!/usr/bin/env node
// Lint Markdown files with the repository's markdownlint dependency and config.
import { existsSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { lint } from "markdownlint/sync";

const files = process.argv.slice(2);
if (files.length === 0) {
  console.error("Usage: node scripts/lint-md.mjs <markdown-file> [...]");
  process.exit(2);
}

const configPath = fileURLToPath(new URL("../.markdownlint.json", import.meta.url));
const config = existsSync(configPath) ? JSON.parse(readFileSync(configPath, "utf8")) : {};
const results = lint({ files, config });

let failed = false;
for (const [file, errors] of Object.entries(results)) {
  if (errors.length === 0) {
    console.log(`OK: ${file}`);
    continue;
  }
  failed = true;
  for (const error of errors) {
    const detail = error.errorDetail ? ` (${error.errorDetail})` : "";
    console.log(`${file}:${error.lineNumber}:${error.ruleNames[0]} ${error.ruleDescription}${detail}`);
  }
}
process.exit(failed ? 1 : 0);
