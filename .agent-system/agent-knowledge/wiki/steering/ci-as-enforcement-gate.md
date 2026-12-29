---
type: Playbook
title: CI as enforcement gate
description: Use required CI checks as the merge-time control while local hooks provide fast local feedback.
tags: [steering, ci, controls]
generated: { by: github-copilot/coding-agent, at: 2026-09-26T20:54:32Z }
stale_after: 2027-03-26T00:00:00Z
---

# CI as enforcement gate

- Treat CI status checks as the source of merge enforcement.
- Use local hooks to shorten feedback loops, not as the sole control.
- Keep CI controls explicit, deterministic, and aligned with repository policy.
- When a workflow is required both before merge and after merge, prefer `pull_request` as the PR review gate and reserve `push` validation for `main` unless branch-push-only coverage is genuinely needed.
- Use explicit `pull_request.paths` filters to keep PR validation scoped to the files that can change that workflow's outcome, and review those filters whenever new workflow inputs are added.

Related concepts:
- [Cost-tiered agent selection](./cost-tiered-agent-selection.md)
