---
type: Playbook
title: Workstation agent rules
description: Always-read rules specific to this repository, supplementing the shared rules.
tags: [steering, bootstrap, ansible]
generated: { by: github-copilot/coding-agent, at: 2026-12-29T20:55:00Z }
stale_after: 2027-06-29T00:00:00Z
---

# Workstation agent rules

- Prefer Ansible modules and idempotent role tasks.
- For agent sessions, verify lint bootstrap first: confirm hook-based lint prerequisites are active (for example the `.githooks` hooks path and lint dependencies) before relying on pre-commit behavior.
- **Knowledge evaluations temporarily suspended**: CI and the requirement to run or attest behavioral cases are suspended pending [issue #116](https://github.com/brabster/xubuntu-workstation/issues/116). The skipped job does not mean evaluations passed. Review agent-system changes with that coverage gap in mind; do not record a passing attestation for evaluations that were not run.
