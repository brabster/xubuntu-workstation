---
type: Reference
title: OKF Wiki Overview
description: Scope, purpose, and update policy for this repository's OKF-style wiki seed.
tags: [okf, wiki, steering]
generated: { by: github-copilot/coding-agent, at: 2026-09-26T20:54:32Z }
stale_after: 2027-03-26T00:00:00Z
---

# OKF Wiki Overview

This directory is the repository's working OKF-style wiki for agent and contributor bootstrap.

## Bootstrap model

- always-read bootstrap pages should stay minimal:
  - shared [root navigation](../../agent-knowledge/wiki/index.md) and [overview](../../agent-knowledge/wiki/README.md)
  - shared [agent bootstrap rules](../../agent-knowledge/wiki/steering/agent-bootstrap-rules.md)
  - shared [session workflow](../../agent-knowledge/wiki/steering/session-workflow.md)
  - local root navigation (`index.md`)
  - this overview (`README.md`)
  - [workstation agent rules](./steering/local-rules.md)
- local knowledge and policy take precedence over shared guidance
- other steering, linting, and decision pages are lookup-on-demand reference material
- avoid preloading the whole wiki tree unless a task genuinely depends on it

## Purpose

- capture steering from active sessions
- preserve reusable, generalisable repository knowledge
- reduce repeated debate on already-settled trade-offs
- keep future agent runs aligned with current operating intent

## Structure

- [Root index](./index.md): top-level navigation for progressive disclosure.
- [Steering](./steering/): playbooks describing operating principles.
- [Linting](./linting/): lint toolchain behavior and controls.
- [Decisions](./decisions/): canonical ADRs, decision knowledge, and the ADR process.
- [Specification reference](./okf_spec_v0.2.md): imported OKF v0.2 reference from GoogleCloudPlatform/open-knowledge-format.

## Memory versus wiki

- the wiki is the primary repository knowledge system
- Copilot memory should be sparse and complementary:
  - durable user preferences
  - a few expensive-to-rediscover facts
- repository rules, workflow, examples, and decision rationale should live in versioned wiki pages, not in broad memory injection

## Shared and local knowledge

- `.agent-system/agent-knowledge/` holds general guidance shared across repositories
- `.agent-system/local/wiki/` (this directory) holds knowledge specific to this repository
- [ADR 0002](./decisions/0002-shared-knowledge-framework.md) covers moving the shared directory to [brabster/agent-knowledge](https://github.com/brabster/agent-knowledge), consumed as a pinned submodule; until that happens it is an ordinary directory here

## Authoring rules (OKF v0.2 aligned)

- non-reserved `.md` files are concept documents and include YAML frontmatter with at least a non-empty `type`
- repository-authored or locally maintained non-reserved concept documents (that is, concept pages other than reserved filenames such as `index.md` or `log.md`), including imported reference snapshots that this repository keeps as first-class local copies, should record `generated.by`, `generated.at`, and `stale_after` so authorship and review freshness stay queryable in frontmatter
- reserved filenames `index.md` and `log.md` follow OKF section structures when present
- root `index.md` may include only `okf_version` frontmatter
- prefer links to canonical concepts over duplicate prose

## Update policy

- add only durable, reusable knowledge
- prefer evidence-backed statements over assumptions
- keep entries short, practical, and action-oriented
- keep workflow guidance aligned with review tooling expectations, including checking that merge request descriptions still match the agreed approach after material changes
- when a decision changes, update the wiki entry and link the relevant ADR/PR
- record consequential architectural or workflow choices using the [ADR process and template](../../agent-knowledge/wiki/decisions/adr-process.md); decisions under review are not accepted policy
- add new canonical guidance in the decomposed section pages (`steering/`, `linting/`, `decisions/`)
- use git history and `CHANGELOG.md` as the default change record for wiki updates; add a dedicated `log.md` only when a subtree needs extra human-written scope history beyond what normal repository history provides
