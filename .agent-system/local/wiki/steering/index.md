# Steering

Repository-specific steering. Also see the [shared steering](../../../agent-knowledge/wiki/steering/index.md).

* [Workstation agent rules](./local-rules.md) - Always-read rules specific to this repository.
* [Workstation CI rules](./workstation-ci-rules.md) - Install-test and role-guard rules.
* [Dependency evidence checks](./dependency-evidence.md) - Scope and validation of resolved-version and SBOM artifacts.
* [Recent-Ubuntu simple paths](./recent-ubuntu-simple-paths.md) - Optimise for recent vanilla Ubuntu/Xubuntu installs and avoid extra branches unless evidence requires them.
* [CI role guard review](./ci-role-guard-review.md) - Keep CI guards only for genuinely incompatible roles and remove them when coverage can be regained.
* [CI feedback playbook ordering](./ci-feedback-playbook-ordering.md) - Move active or failing roles earlier in the playbook when faster CI evidence is worth the reordering.
