#!/usr/bin/env bash
#
# PostToolUse nudge — rl_and_control
#
# After an Edit/Write/MultiEdit, if the touched file is book content, emit a
# reminder (via hookSpecificOutput.additionalContext) pointing the main agent at
# the matching read-only review subagent. The hook does NOT invoke the agent
# itself — it nudges; the main agent decides.
#
#   guides/web/src/content/chapters/*.mdx  -> chapter-auditor + prose-pedagogy-reviewer
#   experiments/**                         -> companion-verifier
#   guides/web/bibliography.bib            -> citation-link-auditor
#
# Contract: read-only, fail-open (never block an edit), fast (<100ms). Requires jq.
#
# Ported from ssm-foundations/.claude/hooks/chapter-review-nudge.sh, retargeted to
# this repo's guides/web/ + experiments/ layout.
set -uo pipefail

input=$(cat 2>/dev/null) || exit 0
fp=$(printf '%s' "$input" | jq -r '.tool_input.file_path // .parameters.file_path // empty' 2>/dev/null) || exit 0
[ -z "$fp" ] && exit 0

msg=""
case "$fp" in
  *guides/web/src/content/chapters/*.mdx)
    chap=$(basename "$fp")
    msg="Edited chapter ${chap}. Before advancing its frontmatter status:, consider delegating to the chapter-auditor subagent (STYLE.md + mechanical gates: make lint/validate/status-check) and the prose-pedagogy-reviewer subagent (teaching quality). Both are read-only."
    ;;
  *experiments/*)
    msg="Edited companion code (${fp#*experiments/}). Consider delegating to the companion-verifier subagent to run the python/jax/julia suites, check JAX<->Julia parity, and confirm figure/caption claims."
    ;;
  *guides/web/bibliography.bib)
    msg="Edited bibliography.bib. Consider delegating to the citation-link-auditor subagent for bibkey hygiene, <Cite> resolution, and cross-repo link freshness."
    ;;
  *)
    exit 0
    ;;
esac

esc=$(printf '%s' "$msg" | jq -Rs .)
cat <<EOF
{
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": $esc
  }
}
EOF
exit 0
