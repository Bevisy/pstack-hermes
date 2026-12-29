### Autopilot-stack

Follow steps 1 through 4 of `autopilot-full.md`. Do not merge. Base a PR on another branch only when its change depends on that branch. Keep unrelated work independent. If a parent changes, check dependent diffs and rerun the affected checks on the resulting heads. Keep published history unless the user explicitly authorized a rewrite.

Stop at handoff. List each PR, its base, head, verification result and pending gates. Keep the no-merge constraint in every worker brief and checkpoint.
