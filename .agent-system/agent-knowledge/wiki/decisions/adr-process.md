---
type: Playbook
title: Architecture decision records
description: Record consequential choices as discoverable wiki concepts with review through pull requests.
tags: [decisions, adr, workflow]
generated: { by: github-copilot/coding-agent, at: 2026-12-29T15:32:35Z }
stale_after: 2027-06-29T00:00:00Z
---

# Architecture decision records

Use ADRs for consequential architectural or workflow choices with meaningful
alternatives or lasting consequences. Routine implementation details belong in
PR descriptions, not new ADRs.

ADRs belong to the repository making the decision, in its own
`.agent-system/local/wiki/decisions/`, not in the shared knowledge base.

1. Copy the [ADR template](./adr-template.md) to a descriptive filename with
   the next unused four-digit number in that directory. Keep existing numbers
   stable and resolve numbering conflicts before merge.
2. Record the context, decision, alternatives, and consequences. Include
   security and compliance implications and reconsideration triggers when
   relevant. Follow the wiki's frontmatter and freshness conventions.
3. Present the ADR explicitly as a decision for approval in its PR. An ADR
   in an open PR is under review, not accepted policy; merging that PR accepts
   the decision. Do not merge an undecided proposal as an accepted ADR.
4. Preserve accepted rationale. For a materially different decision, create a
   new ADR and link it to the old one; link the old record forward as well.
   Clarifications and implementation evidence may be added without rewriting
   the original rationale.
5. Link the record from that repository's decisions index. PRs may reference
   relevant ADRs; ADRs need no mandatory PR, status, or decision-date fields.

Update directly related wiki guidance and the changelog. For agent-system
changes, follow the evaluation guidance in the
[session workflow](../steering/session-workflow.md).
