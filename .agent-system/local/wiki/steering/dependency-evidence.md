---
type: Playbook
title: Dependency evidence checks
description: Scope and validation of this repository's resolved-version and SBOM artifacts.
tags: [steering, dependencies, sbom]
generated: { by: github-copilot/coding-agent, at: 2026-12-29T20:55:00Z }
stale_after: 2027-06-29T00:00:00Z
---

# Dependency evidence checks

- Do not inventory the user's pre-existing distro package baseline in repository-generated dependency evidence; treat the chosen OS installation as an external prerequisite and capture only the dependency surface the repository adds or manages directly.
- Validate generated evidence artifacts with repository-owned tests and simple structural checks: the manifest and SBOM should parse as JSON, the manifest `package_count` should match the number of emitted packages, the SBOM should report `SPDX-2.3`, and `documentDescribes` should align with the generated package entries.
- When debugging artifact validity, run the generator locally first and inspect the emitted `resolved-versions.json` and `sbom.spdx.json` before relying on CI uploads alone.

Related concepts:
- [Dependency update governance](../../../agent-knowledge/wiki/steering/dependency-update-governance.md)
