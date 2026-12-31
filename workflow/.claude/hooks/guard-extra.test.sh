#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
guard="$root/.claude/hooks/guard.sh"
set +e
printf 'invalid' | "$guard" >/dev/null 2>&1
status=$?
set -e
test "$status" = 2
echo 'OK: entrada inválida bloqueada.'
