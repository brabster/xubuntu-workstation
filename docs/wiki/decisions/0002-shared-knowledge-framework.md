---
type: Decision
title: Separate the reusable knowledge framework from repository knowledge
description: Share reusable knowledge setup while retaining local policy and reviewed consumer adoption.
tags: [decisions, adr, kb]
generated: { by: github-copilot/coding-agent, at: 2026-12-29T15:32:35Z }
stale_after: 2027-06-29T00:00:00Z
---

# ADR 0002: Separate the reusable knowledge framework from repository knowledge

## Context

The KB approach developed in this repository is now being used in other
repositories. Keeping independently maintained copies of reusable setup can
cause drift and repeated review. Centralizing all knowledge, however, would
mix project-specific rules and decisions with generic framework guidance.

This repository already uses a minimal agent bootstrap, lookup-on-demand wiki
pages, canonical ADRs in `docs/wiki/decisions/`, and repository-specific knowledge
evaluations. Those boundaries should survive extraction.

## Decision

Use a dedicated repository for the reusable knowledge framework, with
reviewed local copies in consuming repositories.

- The shared framework owns bootstrap conventions, wiki structure, generic
  steering, ADR templates, and reusable validation guidance.
- Consumers retain domain knowledge, operational rules, canonical project
  ADRs, and repository-specific evaluations. Local overrides are explicit;
  shared guidance must not implicitly override repository policy.
- Consumers propose generalizable improvements through upstream PRs. Remove
  repository-specific or sensitive material before contributing.
- Contribution and adoption are separate: an upstream merge does not
  automatically change consumer instructions. Each consumer adopts updates
  through its own reviewed PR and relevant checks and behavioral evaluations.
- Adoption PRs record the upstream repository and commit plus any local
  customizations, so the copied baseline and deviations are reviewable.
- Begin with ordinary Git copies and PRs, without custom synchronization
  tooling or runtime fetching. Automate adoption only after there is evidence
  that the manual workflow warrants it.

This ADR records the direction only. Creating the shared repository,
choosing its name and visibility, extracting files, and implementing update
automation remain separate work; no extraction has happened.

A proposed successor, [ADR 0003](./0003-reuse-knowledge-repository-through-submodules.md),
reconsiders the distribution mechanism in light of an existing consumer. Until
that proposal is accepted, this ADR remains the current decision.

## Alternatives

| Option | Benefits | Drawbacks |
| --- | --- | --- |
| Shared framework with reviewed local copies | One upstream improvement path; explicit adoption; local policy stays visible | Copies require updates and customization tracking |
| Template repository only | Simple initial bootstrap | Existing consumers drift without an update process |
| Git submodule or subtree | Explicit upstream relationship | More Git complexity and awkward local customization |
| Runtime fetching of shared guidance | Immediate propagation | Network dependency and instructions changing without consumer review |
| Centralize every repository's knowledge | One storage location | Blurs ownership, exposes unrelated context, and couples project decisions |

## Consequences

- Generic improvements can be reviewed once upstream, while consumer adoption
  remains independently controlled.
- Local knowledge remains useful without network access to the shared repository.
- Reviewers must distinguish reusable framework changes from local policy.
- Manual adoption can lag, and provenance needs deliberate maintenance.
- Each repository still owns acceptance and supersession of its own ADRs.

## Security and compliance assessment

- Threat model: shared instructions can influence agent actions across multiple
  repositories; upstream compromise, accidental policy changes, or sensitive
  contributions could propagate harm.
- Rationale: reviewed local snapshots, recorded provenance, explicit local
  policy, and consumer-side evaluation limit automatic propagation. Upstream
  contributions must exclude secrets and private project knowledge.
- Net risk: this documentation-only decision leaves workstation runtime risk
  unchanged. The adoption model reduces propagation risk relative
  to runtime fetching, but creates a shared source that still needs normal
  access control and review.
- UK Cyber Essentials: no current change to workstation controls. Future
  extraction should preserve controlled changes, least-privilege repository
  access, and maintained guidance; this is not itself a compliance guarantee.

## Reconsideration triggers

- Manual adoption repeatedly causes material drift or consumes substantial effort.
- Many consumers need identical changes with few local customizations.
- Shared guidance repeatedly conflicts with local policy.
- Consumer evaluations reveal that the framework/local boundary is ineffective.
- Git-native integration demonstrably reduces maintenance without weakening
  review or local ownership.
