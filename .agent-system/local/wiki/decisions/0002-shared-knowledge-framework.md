---
type: Decision
title: Share general knowledge through an agent-knowledge submodule
description: Keep general knowledge in brabster/agent-knowledge, pinned as a submodule, with repository knowledge local.
tags: [decisions, adr, kb]
generated: { by: github-copilot/coding-agent, at: 2026-12-29T21:00:00Z }
stale_after: 2027-06-29T00:00:00Z
---

# ADR 0002: Share general knowledge through an agent-knowledge submodule

## Context

This repository's wiki mixed general working preferences with workstation
specifics. [tw-site-mkdocs](https://github.com/brabster/tw-site-mkdocs)
consumes the whole repository as a submodule to reach the general part, so it
also receives content that does not apply to it.

## Decision

- General knowledge for @brabster's repositories lives in the public
  [brabster/agent-knowledge](https://github.com/brabster/agent-knowledge)
  repository. It reflects the owner's preferences rather than a neutral
  framework.
- Every consumer, including this repository, uses the same layout: the shared
  submodule at `.agent-system/agent-knowledge/` and its own knowledge at
  `.agent-system/local/wiki/`. Local knowledge and policy take precedence.
- Consumers pin a commit and adopt changes through a reviewed PR. Instructions
  are not fetched or advanced at agent runtime.
- Agents initialize the submodule if it is empty, and stop and report if that
  fails.

Rollout: this change splits the knowledge in place, with the shared part as an
ordinary directory. That directory then seeds the new repository and is
replaced here by the submodule. Consumer migration is a separate change.

## Alternatives

| Option | Benefits | Drawbacks |
| --- | --- | --- |
| Separate shared repository as a submodule | Consumers receive only general content; one source; same layout everywhere | Submodule setup; shared changes need two PRs |
| This whole repository as a submodule | No new repository | Consumers receive workstation content and must filter it |
| Copied templates | No submodule | Copies drift |
| Runtime fetching | Always current | Unreviewed instruction changes and a network dependency |

## Consequences

- Submodules are not cloned by default.
- Adopting a shared change takes an upstream PR and then a pin update in each
  consumer.
- Relative links into a submodule do not work in the GitHub web view.
- Search tools may skip hidden directories.

## Security and compliance assessment

- Threat model: shared guidance can influence agents in several repositories,
  and a public repository could expose private project details.
- Rationale: pinned commits and reviewed updates control propagation; shared
  contributions must exclude secrets and repository-specific information.
- Net risk: slightly increased by the additional instruction source, reduced
  for consumers that no longer receive irrelevant guidance. Workstation
  execution and access are unchanged.
- UK Cyber Essentials: workstation controls are unchanged. This is not a
  compliance claim.

## Reconsideration triggers

- Submodule setup or two-step updates create recurring problems.
- Local overrides of shared guidance become common.
