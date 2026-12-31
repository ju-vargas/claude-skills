# test-review (Claude Code skill)

Reviews unit and integration tests for Go web servers, Vue frontends, and C/C++, using TDD priorities; assesses regression, security, and load testing needs; checks that AI-written tests and refactors have not weakened behavior.

## Install
- Personal (all projects): copy this folder to `~/.claude/skills/test-review/`
- One project: copy to `<repo>/.claude/skills/test-review/` and commit it
- Use: ask "review my tests", or run `/ferramentas:test-review`

## Configure
Copy `assets/test-review.config.example.yaml` to `<repo>/.claude/test-review.yaml`.
Project-specific guidance goes in `<repo>/.claude/test-review/references/*.md` (listed under `references.extra`).

## Extend
- New language: add `references/<language>.md` (copy the structure of `go.md`: idioms, version-sensitive points, commands, common findings) and add a row to the routing table in `SKILL.md`.
- New kind of testing (accessibility, contract, chaos): add a reference file plus a row in the routing table and a line in Step 5.
- Dedicated security skill later: start from `references/security-testing.md` and move section 2 into it.
