---
type: Playbook
title: Workstation CI rules
description: Install-test and role-guard rules for this repository's CI.
tags: [steering, ci]
generated: { by: github-copilot/coding-agent, at: 2026-12-29T20:55:00Z }
stale_after: 2027-06-29T00:00:00Z
---

# Workstation CI rules

- Prefer `test_install` and similar smoke tests to invoke `bootstrap.sh` after any CI-only preparation so validation exercises the same dependency-setup path users run.
- Guard roles out of CI only when the environment is genuinely incompatible, and restore them to CI once a compatible implementation exists.
- When actively iterating on a failing role, consider moving it earlier in the playbook so CI reaches the failure sooner and shortens the evidence loop.

Related concepts:
- [CI as enforcement gate](../../../agent-knowledge/wiki/steering/ci-as-enforcement-gate.md)
- [CI role guard review](./ci-role-guard-review.md)
- [CI feedback playbook ordering](./ci-feedback-playbook-ordering.md)
