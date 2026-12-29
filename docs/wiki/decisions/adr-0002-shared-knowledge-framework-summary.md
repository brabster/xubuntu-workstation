---
type: Reference
title: ADR 0002 shared knowledge framework summary
description: Proposed boundary between a reusable knowledge framework and local repository knowledge.
tags: [decisions, adr, kb]
resource: ../../adr/0002-shared-knowledge-framework.md
generated: { by: github-copilot/coding-agent, at: 2026-12-29T14:51:27Z }
stale_after: 2027-06-29T00:00:00Z
---

# ADR 0002 shared knowledge framework summary

- Decision status: proposed, not accepted or implemented.
- Proposed approach: shared reusable framework with reviewed local copies;
  repository-specific knowledge, policy, ADRs, and evaluations remain local.
- Contribution and adoption are separate: upstream PRs improve the framework;
  consumers adopt changes through their own reviewed PRs.
- Record the upstream commit and local customizations; do not fetch changing
  instructions at runtime or let shared guidance implicitly override local policy.
- Repository creation, extraction, and synchronization tooling are deferred.

Canonical source:
- [ADR 0002: Separate the reusable knowledge framework from repository knowledge](../../adr/0002-shared-knowledge-framework.md)

Related concepts:
- [ADR process and template](../../adr/README.md)
