#!/usr/bin/env bash
set -euo pipefail
guard="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/guard.sh"
repo=$(mktemp -d)
trap 'rm -rf "$repo"' EXIT
git init -q --initial-branch=main "$repo"

check() {
  local expected=$1 command=$2 output status=0 actual=pass
  output=$(jq -n --arg command "$command" --arg cwd "$repo" \
    '{cwd:$cwd,tool_input:{command:$command}}' | "$guard" 2>/dev/null) || status=$?
  if ((status == 2)); then
    actual=deny
  elif ((status != 0)); then
    actual="unexpected exit $status"
  elif [[ -n $output ]]; then
    actual=$(jq -er '.hookSpecificOutput | select(.hookEventName == "PreToolUse") | .permissionDecision' <<<"$output")
  fi
  if [[ $actual != "$expected" ]]; then
    echo "FALHA: $command (esperado $expected, retornou $actual)" >&2
    return 1
  fi
  echo "OK ($expected): $command"
}

check pass 'git status --short'
check pass 'git log --oneline'
check pass 'gh issue view 42'
check deny 'git commit -m "docs: atualizar"'
git -C "$repo" symbolic-ref HEAD refs/heads/feature/teste
check ask 'git commit -m "feat(core): ajustar regras; atualizar docs"'
check deny 'git switch main && git commit -m "ajuste"'
check deny 'git -C ../other commit -m "ajuste"'
check deny 'git commit -m "ajuste" && git switch main'
check ask 'git push origin feature/teste'
check deny 'git push --force-with-lease origin feature/teste'
check ask 'git reset --hard HEAD'
check ask 'git clean -fd'
check ask 'gh issue create --title "Ajustar docs"'
check ask 'rm -rf ./build'
check ask 'terraform destroy'
