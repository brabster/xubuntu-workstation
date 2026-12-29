# Knowledge base evaluations

**Temporarily suspended:** the CI `kb_evals / evals` job is skipped, and
behavioral runs and attestations are not required while
[issue #116](https://github.com/brabster/xubuntu-workstation/issues/116) is
addressed. A skipped job does not mean evaluations passed; agent-system
changes lack this CI coverage. The job name is retained for existing required
status checks. GitHub treats skipped jobs as successful for required checks,
so those checks do not enforce evaluation during the suspension.

`kb.json` contains representative questions, expected answers, and evidence.
Run the optional offline evidence checks with:

```sh
python3 -m unittest discover -s tests -p 'test_kb_evals.py'
```

These checks verify evidence excerpts, not agent behavior. They also remain
part of the `ansible_lint` workflow's full unit-test discovery when that
workflow runs.

For an optional manual behavioral evaluation, run every case as a separate
prompt in the current agent session. Compare each response with its
`expected_answer` and verify its claims against `expected_evidence`. Only
after all cases pass, the recorder can record a passing attestation:

```sh
python3 .github/scripts/agent_eval_attestation.py
```

The recorder asks for confirmation and writes case IDs, time, result, and a
digest of agent-system inputs to `evals/agent-eval-attestation.json`. The
suspended CI check previously used `--check` to validate this evidence. The
confirmation is not proof that cases ran or an automated judgment of answer
quality; a human reviewer should verify any recorded evaluation. The existing
attestation may be stale and is not evidence that the current system passed.
Never record a pass for cases that were not run.

Add a case when an important agent-system question should remain answerable.
Keep evidence excerpts short and specific to the source.
