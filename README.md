# hermes-pstack

Run [Lauren Tan’s pstack](https://github.com/cursor/plugins/tree/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack) in [Hermes Agent](https://github.com/NousResearch/hermes-agent). Choose a workflow for a task, or call a focused skill directly. The package exposes 60 skills and 22 playbooks through the `pstack` namespace. It adds no startup hooks or model configuration.

## Install

Use a Hermes build with Agent Plugins v1 and interactive plugin skill commands. Tested with Hermes Agent 1.1.2.

```sh
hermes plugins install Bevisy/hermes-pstack --enable
hermes plugins show pstack
hermes plugins doctor --ci pstack
```

Start a fresh Hermes session. Restart a long-running gateway at a convenient time if it still has the previous plugin set. Try a read-only task first.

```text
/pstack:setup-pstack
/pstack:poteto-mode Trace how this project loads configuration. Cite files and leave the tree unchanged.
```

In clients without plugin slash commands, ask Hermes to load `pstack:poteto-mode` with `skill_view` and include the task in the same message. Setup checks the live tools and leaves settings alone.

## Choose a workflow

| Command | Example request |
| --- | --- |
| `/pstack:poteto-help` | Which playbook fits an intermittent timeout? |
| `/pstack:poteto-mode` | Reproduce the timeout, fix the cause and repeat the same test. Keep the patch local. |
| `/pstack:how` | Trace a request from the handler to the database. |
| `/pstack:interrogate` | Review this diff and report only reproducible failures. |
| `/pstack:arena` | Compare two parser designs against the same fixtures. |
| `/pstack:swarm` | Split a compatibility check across the supported platforms. |
| `/pstack:benchmark-checklist` | Check that the before and after runs used comparable workloads. |

See the [playbooks](skills/poteto-mode/playbooks), [skill directory](skills) and [Hermes adapter](skills/poteto-mode/references/hermes.md).

## Runtime behavior

- The parent coordinates `delegate_task`, assigns separate worktrees to concurrent writers, and verifies the results. Multiple workers can share one model. Cross-vendor review needs evidence of different providers. If delegation is unavailable, the parent can work serially and identify missing independent checks.
- The workflows use Hermes session search and available verification tools. Cursor cloud agents, Automations and Bugbot provisioning are unavailable. The bot UI skill can use an existing authorized endpoint or produce a local preview. The worktree audit reports Git evidence and leaves usage verification to the operator.
- The user controls publishing, merges, deployments and destructive operations. A request for an explanation or review stays read-only. When using Ponytail, keep one owner for a PR workflow. This package leaves Ponytail's mode and active `shortcut:` comments intact.
- The optional GitHub watcher uses `gh` and Bun and installs its locked dependencies on first use. The statechart helper needs a compatible Node.js or Bun runtime. Live verification paths may also require Lean or TLA+ tooling. Inspect the selected skill before running its helper.

To disable the plugin, run `hermes plugins disable pstack` and start a fresh session.

## Verify a checkout

```sh
hermes plugins validate .
hermes plugins doctor --ci .
# Use a Python environment with Hermes Agent and its dependencies installed.
python tests/smoke.py
```

The smoke test uses a temporary Hermes home. It checks plugin command registration, skill reads, prompt construction, role files and playbook access. It makes no model calls or GitHub writes. Running a workflow against a live service requires that service and its credentials.

## Upstream and license

This standalone port starts with the `pstack/` subtree of [cursor/plugins at 21a2ea88a](https://github.com/cursor/plugins/tree/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack), version `0.15.51`, by Lauren Tan. The [initial import](https://github.com/Bevisy/hermes-pstack/commit/c95a4a5a93edc18e11785dc547e27a8678420e1b) has the same Git tree ID as that directory (`defc4895e1ba72b7192d051a9560ee9d0c6ad363`). [Compare the Hermes changes](https://github.com/Bevisy/hermes-pstack/compare/c95a4a5a93edc18e11785dc547e27a8678420e1b...main). The original [MIT license](LICENSE) is included.
