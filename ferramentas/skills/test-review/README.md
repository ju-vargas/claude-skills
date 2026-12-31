# test-review

Reviews unit and integration tests for Go web servers, Vue frontends, and C/C++, using TDD priorities; assesses regression, security, and load testing needs; checks that AI-written tests and refactors have not weakened behavior.

It is part of the `ferramentas` plugin: see the [repository README](../../../README.md) to install it. Ask "review my tests" / "revise meus testes", or run `/ferramentas:test-review`.

## Configure
Optional. Copy `assets/test-review.config.example.yaml` to `<repo>/.claude/test-review.yaml` and uncomment only what applies to the project. Without a config, the skill only reads the tests; it runs them if you ask.

Project-specific guidance goes in `<repo>/.claude/test-review/references/*.md`.

## Extend
- New language: add `references/<language>.md` (copy the structure of `go.md`: idioms, version-sensitive points, commands, common findings) and add a row to the routing table in `SKILL.md`.
- New kind of testing (accessibility, contract, chaos): add a reference file plus a row in the routing table and a line in Step 5.
