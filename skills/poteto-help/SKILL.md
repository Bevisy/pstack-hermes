---
name: poteto-help
description: Explain pstack in Hermes and choose a skill or playbook for a task.
disable-model-invocation: true
---

# Help with pstack

For a help request, suggest a single qualified command and explain what evidence it should produce. Leave the actual task for the user to initiate. Check the matching skill before quoting it. Where slash commands are unavailable, suggest asking Hermes to load the qualified skill by name.

- Check this environment with `/pstack:setup-pstack`.
- Route a task through `/pstack:poteto-mode`. For its playbook list, read `pstack:poteto-mode` and the matching `playbooks/<slug>.md`.
- Compare designs with `/pstack:architect` or trial competing solutions with `/pstack:arena`.
- Request review without edits with `/pstack:interrogate`. Divide independent work with `/pstack:swarm`.
- Choose `/pstack:tdd` for a failing regression test or `/pstack:benchmark-checklist` for a measurement review.
- Load `references/hermes.md` under `pstack:poteto-mode` for tool mappings, permissions and limits. State any missing capability that affects the request.
