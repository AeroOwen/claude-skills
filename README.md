# claude-skills

Personal Claude Code skills.

## Skills in this repo

- `codex-complex`: multi-perspective Codex workflow for complex or ambiguous tasks.
- `sonnet-check`: one independent Sonnet review of finished work, with the main model deciding what to fix.
- `photo-to-freecad`: rebuild a part in FreeCAD (parametric, assembly, STEP, TechDraw) from photos and dimensions; needs FreeCAD 1.x with the CADPilot MCP server.
- `study-set-creation`: builds an interactive HTML study page from uploaded theory PDFs (written in Spanish).
- `cosmic-patrocinis`: runs a team sponsorship email campaign from a shared Google Sheet: an Apps Script mail merge sends the batches (with a daily warm-up limit, duplicate-domain and bounce/opt-out protection) and Claude handles follow-ups and replies through the Gmail and Sheets connectors, always with approval before sending (written in Catalan; `assets/` has the script and the Sheet template).

Copy a folder into `~/.claude/skills/` to use it.

## Not included (install from the source)

Plugins:
- `codex` from `openai/codex-plugin-cc`
- `context-mode` from `mksglu/context-mode`
- `orchestrator` from `tarikfp/claude-orchestrator`

Third-party skills:
- `graphify`
- Anthropic's built-in document and workspace skills (docx, pdf, xlsx, pptx, skill-creator, etc.)
