---
name: no-comments
description: "Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints."
disable-model-invocation: true
---

# No comments

Before running this workflow, load `skill_view(name="pstack:poteto-mode", file_path="references/hermes.md")` once for Hermes tool names, limits and permissions.

Read `references/comment-sicko.md` from `pstack:poteto-mode`. Use `delegate_task` for an independent read-only review when available. Pass the role and the requested scope. Default to the branch diff against its actual base, including local changes. Do not assume the default branch name.

Verify proposed deletions against the current code. Preserve `shortcut:` markers for existing limitations. Report findings without edits for review requests. For requested cleanup, apply only supported changes in scope, run the relevant checks and report retained constraints. Route code redesign to **architect** if it is part of the request.
