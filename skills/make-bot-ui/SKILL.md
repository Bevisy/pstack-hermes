---
name: make-bot-ui
description: Build a local operator interface for an existing authorized bot integration in Hermes.
disable-model-invocation: true
---

# Bot control page in Hermes

Identify the operation, authenticated endpoint, supported input schema, allowed users and visible success signal. Inspect an existing contract before wiring a request. Cursor Automations and its sender keys are unavailable here. If a working integration is required and the endpoint is missing, identify that blocker. Offer a local preview with disabled actions, clearly labeled as a preview.

Use the project's own frontend tooling or a small standalone HTML page. Keep credentials on the server. Validate requests and enforce authorization there. Use a same-origin endpoint, require confirmation for destructive actions, and prevent double submission. Do not expose a local server, provision a tunnel, install a service or schedule jobs without permission.

Exercise validation, pending state, a rejected request and the authorized success path if available. Report which operations reached a live backend. A rendered preview alone does not prove bot delivery.
