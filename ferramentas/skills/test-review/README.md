# test-review

Reviews unit and integration tests in any language, using TDD priorities. It has built-in guides for Go web servers, Vue frontends and C/C++, and researches other stacks when it meets them. It also assesses regression, security, and load testing needs, and checks that AI-written tests and refactors have not weakened behavior.

It is part of the `ferramentas` plugin: see the [repository README](../../../README.md) to install it. Ask "review my tests" / "revise meus testes", or run `/ferramentas:test-review`.

## Configure
Optional. Copy `assets/test-review.config.example.yaml` to `<repo>/.claude/test-review.yaml` and uncomment only what applies to the project. Without a config, the skill only reads the tests; it runs them if you ask.

Project-specific guidance goes in `<repo>/.claude/test-review/references/*.md`.

## New languages
In a stack without a built-in guide, the first review searches the official documentation and saves a short guide, with sources, in `~/.config/test-review/stacks/`. Later reviews reuse it. Searches and page requests carry only names of languages and public tools, never your code. To avoid the permission prompt, add `Edit(~/.config/test-review/**)` to the allowed rules in `~/.claude/settings.json`. Edit or delete a guide there to correct it.

## Extend
- New built-in language (a saved guide is a good start): add `references/<language>.md` (copy the structure of `go.md`: idioms, version-sensitive points, commands, common findings) and add a row to the routing table in `SKILL.md`.
- New kind of testing (accessibility, contract, chaos): add a reference file plus a row in the routing table and a line in Step 5.
