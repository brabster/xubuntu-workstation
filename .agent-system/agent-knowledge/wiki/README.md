---
type: Reference
title: Shared Wiki Overview
description: Scope, purpose, and update policy for the shared knowledge base.
tags: [okf, wiki, steering]
generated: { by: github-copilot/coding-agent, at: 2026-12-29T20:45:00Z }
stale_after: 2027-06-29T00:00:00Z
---

# Shared Wiki Overview

General knowledge and preferences that apply across @brabster's repositories.
In these pages, "the repository" and paths such as `CHANGELOG.md` or
`evals/kb.json` mean the repository being worked on. Its local knowledge and
policy take precedence over this wiki.

## Bootstrap model

- always-read bootstrap pages should stay minimal:
  - root navigation (`index.md`)
  - this overview (`README.md`)
  - [agent bootstrap rules](./steering/agent-bootstrap-rules.md)
  - [session workflow](./steering/session-workflow.md)
- other pages are lookup-on-demand reference material
- avoid preloading the whole wiki tree unless a task genuinely depends on it

## Memory versus wiki

- the wiki is the primary knowledge system
- Copilot memory should be sparse and complementary: durable user preferences
  and a few expensive-to-rediscover facts

## Authoring rules (OKF v0.2 aligned)

Format reference: [Open Knowledge Format](https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/ad30107c31c06aec8a7d5636e0d1058118604e6f/SPEC.md).

- non-reserved `.md` wiki files are concept documents with YAML frontmatter including at least a non-empty `type`
- locally maintained concept documents also record `generated.by`, `generated.at`, and `stale_after`
- reserved filenames `index.md` and `log.md` follow OKF section structures when present
- root `index.md` may include only `okf_version` frontmatter
- prefer links to canonical concepts over duplicate prose

## Update policy

- add only durable, reusable knowledge; keep repository-specific knowledge in that repository
- prefer evidence-backed statements over assumptions
- keep entries short, practical, and action-oriented
- keep merge request descriptions aligned with the agreed approach
- record consequential choices using the [ADR process](./decisions/adr-process.md); decisions under review are not accepted policy
- use git history and the repository's changelog as the change record
