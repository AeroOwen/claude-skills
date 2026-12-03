---
name: codex-complex
description: Multi-perspective Codex workflow for complex or ambiguous tasks that need a design decision before implementation (architecture, method choice, non-trivial refactors). Parallel Codex viewpoints, an Opus decision memo, Codex implementation, independent Codex review, then Claude verification. Use only when Max types /codex-complex or asks for the complex/multi-perspective workflow. For clear-spec tasks use /orchestrator:codex instead.
---

# codex-complex

Load the `orchestrator:codex-delegate` skill first for command patterns and flags. Codex only: never Gemini or other models, never `--dangerously-bypass-approvals-and-sandbox`. Always pass an explicit sandbox flag. Work files go in the scratchpad dir (`$SCRATCH` below).

```
Max -> Claude (orchestrator)
        gate -> analysis only?  -> 1 read-only Codex run -> Claude verifies
             -> clear spec?     -> suggest /orchestrator:codex, stop
             -> complex/ambiguous:
        3 blind Codex POVs (parallel, read-only)
          -> Opus decision memo  (optional Max checkpoint)
          -> Codex implementer (workspace-write)
          -> Codex reviewer (independent)
          -> fix loop (max 2 rounds; design flaw -> back to Opus once)
          -> Claude verifies against the memo -> report
```

## 0. Gate
- Analysis/question only, no code change: run ONE `codex exec -s read-only` with a self-contained prompt, verify its claims against the files, report. Stop.
- Clear spec, obvious approach: tell Max `/orchestrator:codex` fits better, and use it. Stop.
- Otherwise continue. Say in one line that you are using the complex flow and why.

## 1. Brief
Write `$SCRATCH/brief.md`: task, context, exact file paths, constraints, what "done" looks like. Codex sees nothing else, so it must be self-contained.

## 2. Three blind POVs (parallel)
Launch 3 background `codex exec -s read-only --skip-git-repo-check -o $SCRATCH/pov-<name>.md` runs (add `-C <dir>` for the project). Each reads `brief.md` and its own lens only; they never see each other's output.

Default lenses, adapt to the task (e.g. usability / performance / security for UI):
- **academic**: correctness, theory, what the literature or first principles say
- **practical**: simplest thing that works, maintenance, risk, effort
- **data-science**: statistical validity, reproducibility, numerical accuracy, evaluation

Each POV must end with exactly this template, so Opus can compare them:
1. Recommendation (one paragraph)
2. Key risks (max 5)
3. What would change my mind
4. Files/areas affected

## 3. Opus decides
Spawn an Agent with `model: "opus"`. Give it `brief.md` and the three POV files and tell it to write `$SCRATCH/decision.md` containing:
- Chosen approach, and why
- Alternatives rejected, with reasons (do not just blend the three POVs)
- **Acceptance criteria** (concrete, testable). This is the single source of truth for implementer, reviewer and your final check.
- Files to touch and files NOT to touch
- Open questions or assumptions

**Checkpoint**: if the task is high-stakes (data loss, public/outward-facing, large change) or Max asked for it, show Max the memo and wait for approval before implementing.

## 4. Implement
`codex exec -s workspace-write -C <project> -o $SCRATCH/impl.md` (`--full-auto` no longer exists in Codex 0.170; always pass the sandbox explicitly) with a prompt that includes `decision.md` verbatim, mirrors the surrounding code style, and ends with "summarize every file you changed and why".

## 5. Review
Independent Codex review of the diff, judged against `decision.md`:
- Preferred: `codex exec -s read-only -C <project> -o $SCRATCH/review.md` with a prompt pointing at `decision.md`, asking for a verdict per numbered criterion plus `file:line - issue - evidence`. (`codex review --uncommitted` cannot take a custom prompt, so it cannot judge against the memo; use it only for a generic review in a git repo.)

## 6. Fix loop
- Real findings: `codex exec resume --last "<findings and what to fix>"`, then re-review. Max 2 rounds.
- A finding that shows the design itself is wrong: go back to step 3 once, with the finding added to the brief. Not more than once.
- Still failing after that: stop and tell Max what is unresolved. Do not loop further.

## 7. Verify and report
Walk each acceptance criterion in `decision.md` one by one. Review the diff yourself, run the project's tests/typecheck when cheap. Report to Max, briefly: the chosen approach, what changed, review findings and how they were resolved, what you verified, anything unresolved. Offer the memo path in the scratchpad.

## Never trust an exit code from a pipe
After EVERY Codex step, confirm it really ran: the expected files exist (`git status`, `wc -l`), the `-o` output file exists, and no usage error is in the log. A `| tail` pipe hides Codex's exit code, so "completed (exit code 0)" proves nothing. Redirect to a log file instead and check the log.

## Hung runs
Run every Codex step as `perl -e 'alarm shift; exec @ARGV' 600 codex exec ... < /dev/null > log 2>&1` (macOS has no `timeout`; closing stdin avoids a hang on "Reading additional input from stdin..."). If a step shows no log growth and no file changes after a few minutes, kill it and retry once; do not wait indefinitely.
After a Codex step, do not use `codex exec resume --last` for fixes if the most recent Codex session was the reviewer (read-only): start a fresh `codex exec -s workspace-write` that points at the spec and the review file.
Also fix criteria that are impossible at float extremes in the spec itself (e.g. demand a bounded range for clock readings) so the reviewer cannot produce unfixable findings.

## Cost note
This is about five or six Codex/Opus runs per task. Do not use it for tasks with a clear spec.
