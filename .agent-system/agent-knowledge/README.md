# agent-knowledge

Shared agent knowledge for @brabster's repositories: general guidance and
preferences. Repository-specific knowledge stays in each consuming repository.

Start at [the wiki index](wiki/index.md). Keep repository-specific knowledge
in `.agent-system/local/wiki/`, alongside this submodule.

## Use in a repository

```sh
git submodule add https://github.com/brabster/agent-knowledge.git .agent-system/agent-knowledge
```

Then add to the consumer's `AGENTS.md`:

```markdown
- If `.agent-system/agent-knowledge` is empty, run `git submodule update --init`; stop and report if that fails.
- At session start, read `index.md`, `README.md`, `steering/agent-bootstrap-rules.md`, and `steering/session-workflow.md` under `.agent-system/agent-knowledge/wiki/`.
- Then read `.agent-system/local/wiki/index.md`. Local knowledge and policy take precedence over shared guidance.
```

## Change and adopt

Propose improvements here by pull request, without secrets or private
repository details. Consumers adopt them by reviewing a pull request that
advances their pinned submodule commit; nothing updates automatically.
