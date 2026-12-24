#!/usr/bin/env bash
# Post ticket drafts as GitHub issues under a parent issue, with native blocking links.
#
# Usage: publish.sh <draft-folder> <parent-number> <owner/repo>
#        publish.sh --check <draft-folder>    check the drafts for any tracker, and post nothing
#
# Each draft is <NN>-<slug>.md in the shape of TICKET-FORMAT.md. Drafts post in NN order,
# so a draft can only be blocked by a lower NN. Prints one tab-separated row per draft.
#
# The repository is an argument, because the current folder can be in a different repository.
#
# Exit codes: 0 posted or checked, 1 usage, 2 a draft is malformed or the parent issue is not readable, and nothing was posted.
set -euo pipefail

check_only=
if [ $# -eq 2 ] && [ "$1" = --check ]; then
  check_only=1
  set -- "$2" 0 none/none
fi

if [ $# -ne 3 ] || ! [[ $2 =~ ^[0-9]+$ ]] || ! [[ $3 =~ ^[^/[:space:]]+/[^/[:space:]]+$ ]]; then
  echo "usage: publish.sh <draft-folder> <parent-number> <owner/repo>, or publish.sh --check <draft-folder>" >&2
  exit 1
fi

dir=$1
parent=$2
repo=$3
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

# The header is every line before the first "## " heading. The body is the rest.
header() { awk '/^## /{exit} {print}' "$1"; }
body() { awk 'found || /^## /{found=1; print}' "$1"; }
field() { header "$1" | sed -n "s/^$2: //p"; }
automated_re='^### Scenario [0-9]+: .+ \(automated\)$'
hitl_re='^### Scenario [0-9]+: .+ \(HITL, needs .+\)$'

# Check every draft before anything is posted, so a bad draft never leaves half the tickets on GitHub.
problems=()
seen=()
shopt -s nullglob
drafts=("$dir"/*.md)
[ ${#drafts[@]} -gt 0 ] || problems+=("$dir has no .md drafts")

for file in ${drafts[@]+"${drafts[@]}"}; do
  name=$(basename "$file")
  if ! [[ $name =~ ^([0-9]{2})-[a-z0-9-]+\.md$ ]]; then
    problems+=("$name: the file name is not <NN>-<slug>.md, with a lowercase slug")
    continue
  fi
  nn=$((10#${BASH_REMATCH[1]}))
  [ -z "${seen[$nn]:-}" ] || problems+=("$name: another draft also has the number ${BASH_REMATCH[1]}")
  seen[$nn]=$name
done

for file in ${drafts[@]+"${drafts[@]}"}; do
  name=$(basename "$file")
  [[ $name =~ ^([0-9]{2})- ]] || continue
  prefix=${BASH_REMATCH[1]}
  nn=$((10#$prefix))

  [[ $(head -1 "$file") =~ ^#\ $prefix:\ .+ ]] || problems+=("$name: the first line is not '# $prefix: <Title>'")

  statuses=$(field "$file" Status)
  case $statuses in
    ready-for-agent | ready-for-human) ;;
    "") problems+=("$name: the header has no 'Status:' line") ;;
    *) problems+=("$name: the Status is '${statuses//$'\n'/, }', not ready-for-agent or ready-for-human") ;;
  esac

  blocked=$(field "$file" "Blocked by")
  if [ -z "$blocked" ]; then
    problems+=("$name: the header has no 'Blocked by:' line")
  elif [ "$blocked" != "none" ]; then
    if ! [[ $blocked =~ ^[0-9]{2}(,\ ?[0-9]{2})*$ ]]; then
      problems+=("$name: 'Blocked by: $blocked' is not 'none' or a list such as '01, 02'")
    else
      for b in ${blocked//,/ }; do
        if [ -z "${seen[$((10#$b))]:-}" ]; then
          problems+=("$name: it is blocked by $b, but no draft has that number")
        elif [ $((10#$b)) -ge "$nn" ]; then
          problems+=("$name: it is blocked by $b, which posts later. Number the drafts in wave order")
        fi
      done
    fi
  fi

  body "$file" | grep -qx "## What to build" || problems+=("$name: the body has no '## What to build' section")
  body "$file" | grep -qxE "## (How to QA|HITL checks)" || problems+=("$name: the body has no '## How to QA' or '## HITL checks' section")

  kind=$(field "$file" Kind)
  [ -z "$kind" ] || [ "$kind" = wide-refactor ] || problems+=("$name: the Kind is '${kind//$'\n'/, }', not wide-refactor")

  # A ready-for-human ticket or a wide-refactor ticket can have no product behavior, so it needs no stories and no scenarios.
  [ "$statuses" = ready-for-agent ] && [ "$kind" != wide-refactor ] || continue
  body "$file" | grep -qx "## User stories" || problems+=("$name: the body has no '## User stories' section")

  # One row per "### " heading in How to QA and HITL checks: the section, the heading,
  # then 2 if a "QA Walkthrough:" line has a numbered step after it.
  scenarios=0
  while IFS=$'\t' read -r section heading steps; do
    scenarios=$((scenarios + 1))
    if [ "$section" = hitl ]; then
      [[ $heading =~ $hitl_re ]] || problems+=("$name: '$heading' in HITL checks is not '### Scenario <N>: <Name> (HITL, needs <device or tool>)'")
    else
      [[ $heading =~ $automated_re ]] || problems+=("$name: '$heading' in How to QA is not '### Scenario <N>: <Name> (automated)'")
    fi
    [ "$steps" = 2 ] || problems+=("$name: '$heading' has no 'QA Walkthrough:' line with a numbered step after it")
  done < <(body "$file" | awk '
    function flush() { if (h != "") print sec "\t" h "\t" s; h = "" }
    /^## /     { flush(); cur = ($0 == "## How to QA") ? "qa" : ($0 == "## HITL checks") ? "hitl" : ""; next }
    cur == ""  { next }
    /^### /    { flush(); h = $0; sec = cur; s = 0; next }
    /^QA Walkthrough:$/ { s = 1; next }
    s == 1 && /^1\. / { s = 2 }
    END        { flush() }')
  if [ "$scenarios" -lt 2 ] || [ "$scenarios" -gt 5 ]; then
    problems+=("$name: the ticket has $scenarios scenarios, not 2 to 5. Merge or split the ticket")
  fi
done

if [ ${#problems[@]} -gt 0 ]; then
  echo "Nothing was posted. Fix these drafts, then run the script again:" >&2
  printf -- '- %s\n' "${problems[@]}" >&2
  exit 2
fi

if [ -n "$check_only" ]; then
  echo "${#drafts[@]} drafts pass the checks. Nothing was posted."
  exit 0
fi

if ! out=$(gh api "repos/$repo/issues/$parent" --jq .id 2>&1); then
  echo "Nothing was posted. Cannot read the parent issue #$parent in $repo: $out" >&2
  exit 2
fi

for label in ready-for-agent ready-for-human; do
  if ! gh label list --repo "$repo" --search "$label" --json name --jq '.[].name' | grep -qx "$label"; then
    gh label create "$label" --repo "$repo" >/dev/null
  fi
done

# Indexed by draft number. macOS ships bash 3.2, which has no associative arrays.
numbers=()
ids=()

printf 'draft\tissue\ttitle\turl\terrors\n'

for file in "${drafts[@]}"; do
  name=$(basename "$file")
  nn=$((10#${name%%-*}))
  title=$(head -1 "$file" | sed 's/^# [0-9]*: //')
  label=$(field "$file" Status)
  blocked=$(field "$file" "Blocked by")
  errors=""
  body "$file" >"$tmp/body.md"

  url=$(gh issue create --repo "$repo" --title "$title" --body-file "$tmp/body.md" --label "$label")
  number=${url##*/}
  id=$(gh api "repos/$repo/issues/$number" --jq .id)
  numbers[$nn]=$number
  ids[$nn]=$id

  if ! out=$(gh api --method POST "repos/$repo/issues/$parent/sub_issues" -F sub_issue_id="$id" 2>&1 >/dev/null); then
    errors+="sub-issue: ${out//$'\n'/ }. "
  fi

  fallback=()
  if [ "$blocked" != "none" ]; then
    for b in ${blocked//,/ }; do
      b=$((10#$b))
      if ! out=$(gh api --method POST "repos/$repo/issues/$number/dependencies/blocked_by" -F issue_id="${ids[$b]}" 2>&1 >/dev/null); then
        errors+="blocked_by #${numbers[$b]}: ${out//$'\n'/ }. "
        fallback+=("#${numbers[$b]}")
      fi
    done
  fi

  # Without a native link, a Blocked by line in the body is the only record of the block.
  if [ ${#fallback[@]} -gt 0 ]; then
    { printf 'Blocked by: %s\n\n' "$(IFS=,; echo "${fallback[*]}" | sed 's/,/, /g')"; cat "$tmp/body.md"; } >"$tmp/fallback.md"
    gh issue edit "$number" --repo "$repo" --body-file "$tmp/fallback.md" >/dev/null
  fi

  printf '%s\t#%s\t%s\t%s\t%s\n' "$name" "$number" "$title" "$url" "${errors:-none}"
done
