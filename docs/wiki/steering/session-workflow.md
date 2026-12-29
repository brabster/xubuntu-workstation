---
type: Playbook
title: Session workflow
description: Default end-to-end workflow for issue handling, research, planning, implementation, and evidence-driven iteration.
tags: [steering, workflow, research]
generated: { by: github-copilot/coding-agent, at: 2026-10-04T12:21:54Z }
stale_after: 2027-04-04T00:00:00Z
---

# Session workflow

1. **Review the task**: classify whether it needs explanation, diagnosis, planning, or implementation.
2. **Investigate locally first**: inspect repository context, relevant files, logs, tests, and CI evidence.
3. **Research externally only when needed**: if local evidence is insufficient and the question depends on public-domain or vendor information, generate a Gemini prompt, process the results, and repeat only while more rounds materially improve confidence. For dependency or GitHub Actions upgrades, check the latest stable release and authoritative release notes or metadata; verify runtime and runner requirements plus behavior-changing defaults, and select the latest compatible release while preserving current behavior unless a change is intended.
4. **Offer diagnosis**: explain the most evidence-backed understanding of the problem before proposing changes.
5. **Offer options when warranted**: do this for ambiguous, risky, or architectural choices; skip broad option trees for narrow fixes.
6. **Produce a plan for review**: describe the intended path before implementation when the task is non-trivial.
   For consequential architectural or workflow choices, use the [ADR process and template](../decisions/adr-process.md); an ADR under review is not accepted policy.
7. **Keep the merge request description decision-aligned**: keep early MR descriptions high-level while decisions are still fluid, then update them whenever the agreed approach changes materially so reviews and automation stay in sync with the implementation.
8. **Implement incrementally**: make the smallest secure change that satisfies the agreed direction.
9. **Validate on evidence**: run the smallest relevant checks early, then broader validation before completion.
10. **Review non-trivial helper script changes independently**: for repository-owned helper scripts, ask a separate agent to review substantive changes before finalizing.
11. **Keep helper-script tests focused and current**: add or update focused unit tests for repository-owned Python scripts by default, run them locally before finishing, and keep the tests aligned with the script's observable behavior.
12. **Run normal security validation before closing**: do not stop at functional checks for helper scripts or other code changes; complete the usual review and security-validation path as well.
13. **Iterate until accepted**: respond to review, new evidence, or external research by refining the implementation, re-aligning the MR description if needed, and repeating validation.
14. **For agent sessions, verify lint bootstrap first**: confirm hook-based lint prerequisites are active (for example `.githooks` hooks path and lint dependencies) before relying on pre-commit behavior.
15. **Capture reusable lessons before closing**: when a session discovers durable steering, workflow, linting, or decision guidance, update the relevant OKF wiki pages and keep any contributor-facing summary aligned in `CHANGELOG.md`.
16. **Knowledge evaluations temporarily suspended**: CI and the requirement to run or attest behavioral cases are suspended pending [issue #116](https://github.com/brabster/xubuntu-workstation/issues/116). The skipped job does not mean evaluations passed. Review agent-system changes with that coverage gap in mind; do not record a passing attestation for evaluations that were not run.
17. **Maintain evaluation cases where useful**: when changing the knowledge base, `AGENTS.md`, prompts, or agent capabilities, consider whether `evals/kb.json` needs updates for meaningful behavior changes. The offline evidence-integrity test may still be run locally; it does not evaluate agent behavior.

Related concepts:
- [Agent bootstrap rules](./agent-bootstrap-rules.md)
- [Evidence-first diagnostics](./evidence-first-diagnostics.md)
- [Cost-tiered agent selection](./cost-tiered-agent-selection.md)
- [Helper script quality bar](./helper-script-quality-bar.md)
- [Simplicity by default](./simplicity-default.md)
