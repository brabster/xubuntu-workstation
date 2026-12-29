# Architecture decision records

Use ADRs for consequential architectural or workflow choices with meaningful
alternatives or lasting consequences. Routine implementation details belong in
PR descriptions, not new ADRs.

## Process

1. Copy [the template](./template.md) to the next unused four-digit number and
   a descriptive filename, for example `0002-shared-knowledge-framework.md`.
   Keep existing numbers stable; resolve numbering conflicts before merge.
2. Start with **Proposed** status. Record the context, decision, alternatives,
   consequences, security implications, and reconsideration triggers. Set the
   date and add a verified related PR link once a PR exists.
3. Review the proposal through a PR. Change status to **Accepted** only after
   explicit approval of the decision, not merely permission to draft it.
   Use **Rejected** when a reviewed proposal is declined.
4. Preserve accepted rationale. A materially different decision gets a new
   ADR; mark the old one **Superseded**, link both records, and update discovery
   links. Clarifications and implementation evidence may be added without
   rewriting the original rationale.
5. Add a short summary under `docs/wiki/decisions/` and link it from that
   section's index. Canonical status and rationale remain here; summaries must
   link back and stay consistent.

Document directly related guidance and contributor-facing changes in the wiki
and changelog. For agent-system changes, follow the behavioral evaluation and
coverage requirements in the [session workflow](../wiki/steering/session-workflow.md).

## Records

- [ADR 0001: Local lint hook and version management approach](./0001-lint-tooling-approach.md) - Accepted.
- [ADR 0002: Separate the reusable knowledge framework from repository knowledge](./0002-shared-knowledge-framework.md) - Proposed.
