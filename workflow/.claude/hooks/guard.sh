#!/usr/bin/env bash
# PreToolUse de Bash. Inspeciona padrões conhecidos sem executar o comando.
set -u

block() {
  echo "Bloqueado: $1" >&2
  exit 2
}

ask() {
  jq -n --arg reason "$1" '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      permissionDecision: "ask",
      permissionDecisionReason: $reason
    }
  }' || block "não foi possível pedir confirmação."
  exit 0
}

payload=$(cat)
cmd=$(jq -er '.tool_input.command | strings' <<<"$payload" 2>/dev/null) ||
  block "entrada inválida ou jq ausente."

sp='[[:space:]]'
boundary='(^|[[:space:];&|()])'
git_prefix="git($sp+(-C|-c|--git-dir|--work-tree)$sp+[^[:space:]]+|$sp+--[^[:space:]]+)*$sp+"

push=$(grep -oE "${boundary}${git_prefix}push($sp|$)[^;&|]*" <<<"$cmd")
if [[ $push =~ $sp(--force|--force-with-lease|--force-if-includes|-[a-zA-Z]*f[a-zA-Z]*)([=[:space:]]|$) ]]; then
  block "git push com force não é permitido."
fi

if [[ $cmd =~ ${boundary}${git_prefix}commit($sp|$) ]]; then
  # Um commit precisa usar o diretório informado pelo Claude, sem mudar de
  # branch ou de repositório dentro da mesma chamada.
  direct_commit="^${sp}*git${sp}+commit(${sp}|$)"
  # Aspas no texto da mensagem podem conter pontuação de Conventional Commits.
  unquoted=$(sed -E "s/'[^']*'|\"([^\"\\]|\\.)*\"//g" <<<"$cmd")
  if [[ ! $cmd =~ $direct_commit || $cmd == *'$('*
        || $cmd == *\`* || $cmd == *$'\n'*
        || $unquoted == *[\;\&\|\<\>\(\)\"\']* ]]; then
    block "rode git commit sozinho no diretório de trabalho do repositório."
  fi
  cwd=$(jq -er '.cwd | strings | select(length > 0)' <<<"$payload") ||
    block "o diretório de trabalho do commit não foi informado."
  branch=$(git -C "$cwd" symbolic-ref --quiet --short HEAD 2>/dev/null) ||
    block "não foi possível confirmar uma branch ativa para o commit."
  [[ $branch != main ]] || block "commits diretos na main são proibidos."
  ask "Confirme o commit na branch $branch."
fi

git_sensitive="${boundary}${git_prefix}(push|merge|rebase|cherry-pick|revert|clean)($sp|$)"
git_discard="${boundary}${git_prefix}(reset[^;&|]*$sp--hard|restore|checkout$sp+--|branch[^;&|]*$sp(-[dD]|--delete))($sp|$)"
github_write="${boundary}gh$sp+((issue|pr|release|repo)$sp+(create|edit|close|reopen|delete|merge|comment|review|transfer|archive)|project$sp+item-(add|edit|delete))($sp|$)"
shell_delete="${boundary}(rm|rmdir|unlink|shred|mkfs(\.[[:alnum:]]+)?|wipefs)($sp|$)"
infra_write="${boundary}((terraform|tofu)$sp+(apply|destroy)|kubectl$sp+(apply|delete|replace|patch|scale)|docker$sp+((system|volume|image|container)$sp+prune|rm|rmi)|npm$sp+publish)($sp|$)"

if [[ $cmd =~ $git_sensitive || $cmd =~ $git_discard || $cmd =~ $github_write ||
      $cmd =~ $shell_delete || $cmd =~ $infra_write ]]; then
  ask "Esta chamada pode publicar, alterar ou apagar dados. Confirme o alvo e o efeito antes de executar."
fi

exit 0
