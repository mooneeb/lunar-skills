#!/usr/bin/env bash
# PreToolUse hook for Bash. Blocks `gh pr create` and `gh pr edit` unless the
# body comes from a --body-file that the pr skill wrote, which ends with the
# marker line below.
set -euo pipefail

MARKER='<!-- pr-skill -->'

input=$(cat)
command=$(jq -r '.tool_input.command // ""' <<<"$input")
cwd=$(jq -r '.cwd // ""' <<<"$input")

deny() {
  jq -n --arg reason "$1" '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      permissionDecision: "deny",
      permissionDecisionReason: $reason
    }
  }'
  exit 0
}

# Match gh only where a command starts, so that text such as an echo string
# or a commit message that names the command is not blocked.
command_start='(^|[;&|(]|'$'\n'')[[:space:]]*'
if [[ ! $command =~ ${command_start}gh[[:space:]]+pr[[:space:]]+(create|edit) ]]; then
  exit 0
fi
subcommand=${BASH_REMATCH[2]}

body_file=''
if [[ $command =~ (--body-file|-F)(=|[[:space:]]+)(\"([^\"]+)\"|\'([^\']+)\'|([^[:space:]]+)) ]]; then
  body_file=${BASH_REMATCH[4]}${BASH_REMATCH[5]}${BASH_REMATCH[6]}
fi

has_inline_body=false
if [[ $command =~ (--body|-b)(=|[[:space:]]) || $command =~ [[:space:]]--fill ]]; then
  has_inline_body=true
fi

# `gh pr edit` without a new body, such as a label or base change, is allowed.
if [[ $subcommand == edit && -z $body_file && $has_inline_body == false ]]; then
  exit 0
fi

reason="Call the Skill tool with \"pr\" to write the body, then pass its file to --body-file."

if [[ -z $body_file || $body_file == - ]]; then
  deny "$reason"
fi

body_file=${body_file/#\~/$HOME}
if [[ $body_file != /* && -n $cwd ]]; then
  body_file=$cwd/$body_file
fi

if [[ ! -f $body_file ]] || ! grep -qF -- "$MARKER" "$body_file"; then
  deny "$reason"
fi

exit 0
