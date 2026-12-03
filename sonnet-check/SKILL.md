---
name: "sonnet-check"
description: "Use when Max says \"check this\", \"sonnet check\", \"/sonnet-check\" or asks for an independent review of work just produced: one Sonnet reviewer critiques it, then Opus decides what to fix."
---

# Sonnet check

One cheap independent review of a finished output, in the same chat. The main model (Opus) keeps final authority.

## 1. Identify what to check

- Target: the most recent substantial output in this conversation (a draft, answer, analysis, file), unless the user names another one.
- Requirements: the user's original request for that output, plus any constraints stated later in the chat (length, audience, format, style preferences). Copy them verbatim where short.
- If the target is a file, pass its path. Otherwise pass the text. Pass only what the reviewer needs, never the whole conversation.

## 2. Run the reviewer

If the Agent tool is available, launch exactly one subagent: `subagent_type: general-purpose` (or `orchestrate:orch-reviewer` if installed), `model: "sonnet"`, `effort: "medium"` (use `"high"` only for hard technical or mathematical content). Prompt:

```
ROLE: Independent reviewer. You did not write this and owe it nothing.
REQUIREMENTS: <requirements>
DELIVERABLE: <path or text>
CHECK: requirement coverage, factual and numerical correctness (recompute numbers), logic gaps, unsupported claims, missing important points, clarity for the stated audience.
RULES: Every finding needs evidence (quote or location, why it is a problem, and a calculation or source where relevant). No praise. Do not rewrite the deliverable.
OUTPUT (max 250 words):
FINDINGS: numbered; [critical/major/minor] location | problem | evidence | fix
VERDICT: ship as is / revise
```

If the Agent tool is not available, do the review yourself in a separate pass with the same checklist and label it clearly: "Self review (no independent agent available in this environment)." Never claim a Sonnet agent ran when it did not.

## 3. Decide (Opus)

For each finding: ACCEPT or REJECT with a one line reason. Judge on evidence, not on the reviewer's confidence. Verify any disputed number or fact yourself before accepting it.

## 4. Revise once

- Nothing accepted: say so and keep the output unchanged.
- Otherwise apply only the accepted fixes, in the original format (edit the file in place, or give the corrected text). Do not run a second review unless asked.

## 5. Report (short)

- Reviewer: Sonnet subagent (configured model) or self review.
- Accepted findings and what changed, one line each.
- Rejected findings, one line each with the reason.
- Subagent tokens if the Agent tool reported them.

Then give the revised output (or point to the updated file).