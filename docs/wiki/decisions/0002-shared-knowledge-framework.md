---
type: Decision
title: Reuse the existing knowledge repository through pinned submodules
description: Use this repository as the shared knowledge source and let consumers adopt reviewed commits as submodules.
tags: [decisions, adr, kb]
generated: { by: github-copilot/coding-agent, at: 2026-12-29T20:23:00Z }
stale_after: 2027-06-29T00:00:00Z
---

# ADR 0002: Reuse the existing knowledge repository through pinned submodules

## Context

An earlier version of this ADR chose a separate framework repository with
reviewed local copies, but no extraction or consumer migration has happened.
The current proposal replaces that distribution approach with a simpler one,
based on an existing consumer.

[tw-site-mkdocs](https://github.com/brabster/tw-site-mkdocs) already uses this
repository as a Git submodule at `.agent-system/xubuntu-workstation`. Its
`AGENTS.md` points agents to selected shared guidance, while
`.agent-system/local/wiki/` holds site-specific knowledge. This shows that a
consumer can reuse the existing repository without first extracting a new
template repository.

This repository is not wholly generic: it contains workstation policy,
operations, and decisions. A consumer therefore needs a small, intentional
bootstrap that selects relevant pages and makes local policy boundaries clear.
Submodules require initialization and deliberate commit updates, but their
gitlink records the exact upstream commit used by the consumer.

## Decision

Use this repository as the shared source for now; do not create a separate
framework repository or copy a parallel template tree.

- Consumers may add this repository as a submodule and pin it to a reviewed
  commit. Their bootstrap should name only the shared pages relevant to that
  consumer, rather than loading the entire wiki.
- Consumers keep their own policies, domain knowledge, decisions, and
  evaluations in local files. Local policy takes precedence, and irrelevant
  workstation guidance must not be treated as consumer policy.
- Consumers initialize the submodule when setting up a checkout and adopt
  upstream changes by reviewing a PR that updates the recorded submodule
  commit. Do not fetch or execute changing upstream instructions at runtime
  or automatically advance the pinned commit.
- General improvements are proposed and reviewed in this repository. Keep
  consumer-specific or sensitive knowledge local; upstream contribution and
  consumer adoption remain separate changes.

This replaces the earlier ADR 0002 choice to create a separate framework
repository and distribute copied files. Its ownership boundaries, separate
upstream contribution and consumer adoption, and reviewed consumer updates
remain in effect.

## Alternatives

| Option | Benefits | Drawbacks |
| --- | --- | --- |
| Existing repository as a pinned submodule | Reuses the current source and workflow; no extraction or duplicate template tree; each consumer controls its pinned commit | Includes workstation-specific material; requires submodule initialization and Git familiarity |
| Separate framework repository with copied templates | Clean generic boundary and no submodule requirement for consumers | Requires extraction, curation, and a second source to maintain |
| Continue manual copies | Flexible and easy to customize; consumers work without a submodule checkout | Copies drift and provenance/customization records need manual upkeep |
| Runtime fetching of shared guidance | Consumers can see current upstream content immediately | Adds a network dependency and changes agent instructions without a reviewed consumer commit |

## Consequences

- The existing repository remains the single upstream source while the
  consumer set and reusable boundary are small.
- Consumer history records exactly which shared commit was adopted; updates
  remain independently reviewable and may be deferred.
- Consumers must initialize submodules on fresh checkouts and maintain a
  concise list of applicable shared pages. A successful submodule update does
  not make every upstream page relevant or safe to apply locally.
- This avoids the extraction work proposed in the current PR, but does not
  make this workstation-focused repository a generic framework. Reassess if
  its project-specific content makes consumer use confusing or risky.

## Security and compliance assessment

- Threat model: changes to shared agent guidance can influence multiple
  consumers, and upstream contributions could accidentally expose private
  project knowledge.
- Rationale: consumers pin a commit and review updates through their own PRs;
  local policy remains explicit. Upstream changes still require normal review,
  and contributions must exclude secrets and private information. The
  consumer bootstrap must limit guidance to relevant pages.
- Net risk: no runtime fetching or workstation execution/access changes are
  introduced. A shared source can still propagate harmful guidance after a
  consumer approves an update, so consumer review remains essential.
- UK Cyber Essentials: workstation controls are unchanged. Reviewed,
  least-privilege repository access and controlled consumer updates remain
  relevant; this ADR is not a compliance guarantee.

## Reconsideration triggers

- Workstation-specific material repeatedly confuses consumers or causes
  guidance to be misapplied.
- Consumers need a small, stable generic subset that is impractical to select
  from this repository.
- Submodule setup or reviewed commit updates create recurring maintenance
  problems.
- A separate framework can be maintained without duplicating or weakening
  review of the current source.
