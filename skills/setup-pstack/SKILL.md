---
name: setup-pstack
description: Check the pstack installation and delegation capabilities in Hermes Agent.
disable-model-invocation: true
---

# Check pstack in Hermes

This is a read-only check. Load `pstack:poteto-mode` and its `playbooks/investigation.md` with `skill_view`. Report the two results independently. Inspect the live tool schema for `delegate_task`. Describe which workers can run, whether per-task model selection is available, and any limits the host actually reports. Never infer multiple vendors from multiple workers. If delegation is absent, describe the serial fallback.

Use the current Hermes model and delegation settings. No additional setup is required. Do not write rules, change the profile, launch a worker or contact a provider for this check. Give the user a sample command such as `/pstack:poteto-mode Explain how this repository starts. Keep it read-only.`
