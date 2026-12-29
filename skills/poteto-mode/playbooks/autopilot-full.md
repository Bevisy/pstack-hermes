### Autopilot-full

1. Identify the authorized PRs, gates and stop condition. Only an explicit merge request covering these PRs authorizes merging. The parent owns all publication, GitHub writes and integration. An investigation or plan grants no write permission.
2. Assign one worker to each independent change in a separate checkout. Give it the revision, scope and checks. Review the returned diff, remove unrelated code and verify the user-visible behavior. The parent follows `opening-a-pr.md` for authorized PRs and `babysit.md` for review and CI. Record decisions and evidence locally via **show-me-your-work**.
3. Keep independent changes on separate branches from the agreed base. For dependent work follow `autopilot-stack.md` instead. Preserve published history. Pause for branch conflicts that would require rewriting another contributor's work.
4. Use **swarm** with fresh, independent reviewers on the actual PR head. Verify the relevant tests, the live surface and the diff. Record the revision, commands, outcomes and any missing evidence. Recheck changes to the patch or its dependencies. An unmet required check blocks that PR. Keep working on independent items.
5. For an authorized merge, recheck the current head, base, approvals, CI and verification immediately beforehand. Use the forge's expected-head guard. Follow `shipping.md` and confirm the resulting revision. Leave all other PRs open. Preserve required approvals and repository protections.
6. On stop, end active delegates and watchers, reconcile their last reported state and take no further external action. For an authorized unattended run use a finite stop condition and the host's completion signals. Never assume an agent is still running after a session ends.

Report PR links, verified revisions, merge state and remaining gates.
