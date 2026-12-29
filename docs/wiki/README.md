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
  - root navigation (`index.md`)
  - this overview (`README.md`)
  - [agent bootstrap rules](./steering/agent-bootstrap-rules.md)
  - [session workflow](./steering/session-workflow.md)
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

## Standalone framework proposal

[ADR 0002](./decisions/0002-shared-knowledge-framework.md) chooses a shared
framework with reviewed local copies. The following is a proposed way to put
that direction into practice, not an existing repository or an automatic
sync mechanism. Repository name, visibility, maintainers, and permissions
still need an owner decision.

### Upstream layout and extraction

Start a separate Git repository with a README explaining setup, contribution,
review, and adoption. Keep a versioned `templates/` tree that mirrors the
paths consumers will copy:

```text
templates/
  AGENTS.md
  docs/wiki/
    index.md
    README.md
    steering/
      agent-bootstrap-rules.md
      session-workflow.md
    decisions/
      index.md
      adr-process.md
      adr-template.md
```

Derive these templates from the corresponding files here, but remove or
generalize workstation-specific guidance, links, ownership, dates, and
evaluation requirements. Preserve valid links and OKF frontmatter in the
result. The upstream README should explain what each template provides and
how to customize it; include generic validation guidance and examples only
after checking that they are reusable and may be shared. Review licenses
before copying third-party material, including the imported OKF specification.

Keep actual project policy, domain knowledge, ADRs, and evaluation cases in
each consumer, not in the shared templates; never include secrets in the
templates. For example, this repository's Ansible and workstation guidance,
existing decisions, and
`evals/kb.json` remain here. Consumer policy takes precedence where it
explicitly differs from shared guidance.

### Bootstrap a consumer

1. Choose a reviewed upstream commit and copy the needed files from
   `templates/` to the corresponding paths in the consumer. Merge with
   existing files instead of overwriting local knowledge. No network access
   or upstream checkout is required at agent runtime.
2. Adapt the agent entry point, wiki navigation, links, metadata, and generic
   wording to the consumer. Keep local policies and decisions distinct and
   make overrides explicit. Check that the entry point references files that
   actually exist locally.
3. In the consumer's wiki overview, record the upstream repository URL,
   commit SHA, copied source-to-destination paths, and local customizations.
   This is the baseline for the next update, not an instruction to fetch
   and execute upstream content.
4. Submit a consumer PR with the copy and provenance. Review instruction
   changes, links, and local policy conflicts; run the consumer's applicable
   checks and behavioral evaluations where enabled. The current suspension
   of this repository's behavioral evaluations remains in effect.

### Contribute and adopt updates

When work in a consumer reveals reusable guidance, first separate the
general lesson from local details. Remove secrets and private information,
check that the material can be shared, and propose the change in an upstream
PR using an authorized branch or fork. Link the originating work only if it
is accessible and appropriate to share. Review and merge upstream separately;
an upstream merge does not modify any consumer.

To adopt an upstream update, compare the recorded baseline commit with a
chosen newer upstream commit for the copied paths. Review the upstream diff
alongside the consumer's recorded customizations, apply the relevant changes
manually, and resolve conflicts in favor of explicit local policy. In a
separate consumer PR, update the baseline SHA, path mapping and customization
record, explain any omitted changes, and run the applicable checks and
behavioral evaluations. Other consumers may adopt independently or defer.
Use ordinary Git history and PR review; introduce synchronization automation
only if experience shows it is needed.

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
- record consequential architectural or workflow choices using the [ADR process and template](./decisions/adr-process.md); decisions under review are not accepted policy
- add new canonical guidance in the decomposed section pages (`steering/`, `linting/`, `decisions/`)
- use git history and `CHANGELOG.md` as the default change record for wiki updates; add a dedicated `log.md` only when a subtree needs extra human-written scope history beyond what normal repository history provides
