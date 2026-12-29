#!/usr/bin/env bash
# SessionStart hook: report data-root or policy failures to the user and the agent.
set -euo pipefail

main() {
    local root
    root="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
    exec python3 "$root/bin/init-check" --hook
}

if [[ ${BASH_SOURCE[0]} == "$0" ]]; then
    main "$@"
fi
