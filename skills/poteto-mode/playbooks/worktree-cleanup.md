### Worktree cleanup

1. Record disk availability and run the bundled `scripts/worktree-audit.sh [-b <base-ref>] [repo-path]`. Review actual git state for every candidate. The audit cannot infer active Hermes sessions.
2. Check for live workers, session references, locked worktrees, unpushed changes, untracked or ignored files and open PRs. Keep uncertain or active checkouts. A merged commit alone does not prove a tree is disposable.
3. Show the candidate paths and any possible data loss. Remove only specifically authorized, unused clean trees with `git worktree remove <path>`. Respect refusals. Preserve branches, external directories and unrelated simulator state.
4. Recheck `git worktree list` and disk availability. Report reclaimed space and the reason for any retained tree.
