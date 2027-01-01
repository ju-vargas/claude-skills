# Regression protection and AI-assisted refactoring

The core risk, especially when AI writes much of the code: a refactor or feature change keeps the tests green by changing the tests, or changes behavior in places no test watches. This file defines how to review for that and how to prepare before a refactor.

## Contents
1. Review a change for test tampering
2. Before a refactor: pin behavior
3. During and after a refactor
4. Bug fixes always leave a regression test
5. API/contract regression
6. Mutation testing and CI gates
7. Refactor safety checklist

## 1. Review a change for test tampering
When a diff touches both production code and tests, inspect the **test diff first**. Flag as Blocker (until justified) any of:
- Assertions removed, loosened (`Equal` -> `Contains`, exact -> `NotNil`, tolerance widened), or replaced with weaker checks.
- Expected values changed to match new output without a requirement that explains the change.
- Test cases deleted from tables; whole tests deleted or renamed without explanation.
- New skips/disables: Go `t.Skip`, JS `it.skip`/`xit`/`describe.skip`/`test.todo`, C++ `DISABLED_` prefix or `GTEST_SKIP()`, Catch2 `[.]`/`[!mayfail]`, CTest `DISABLED` property.
- Timeouts or retries added around a test; `sleep` added; error ignored in a test.
- Snapshot/golden files regenerated in the same commit as the logic change.
- Mocks changed so a dependency now returns what the new code expects.
Useful read-only commands:
```
git diff --stat -- '*_test.go' '*.spec.*' '*.test.*' '*test*.c' '*test*.cc' '*test*.cpp'
git diff -U2 <base>...HEAD -- <test paths>
git diff <base>...HEAD | grep -nE '^\+.*(t\.Skip|\.skip\(|xit\(|xdescribe|DISABLED_|GTEST_SKIP|TODO)|^-.*(assert|require|expect|EXPECT_|ASSERT_)'
```
A legitimate behavior change updates tests **because the requirement changed**; the report should say which requirement and ask the user to confirm it.

## 2. Before a refactor: pin behavior
If the area to refactor has weak coverage, recommend **characterization tests** first (they record what the code does now so unintended changes show up):
1. Identify the public entry points and observable outputs of the area (functions, HTTP endpoints, CLI output, file formats, DB writes).
2. Feed representative inputs per equivalence class plus boundaries and error cases; record outputs (as explicit assertions, or small golden files for large outputs).
3. Run them against the **unchanged** code; they must pass. Commit them **separately, before** the refactor.
4. Mark in the test name or a comment that they are characterization tests and that expected values were not checked against a requirement. Where the recorded behavior looks wrong, list it as a separate question for the user; do not "fix" it during the refactor.
5. Prefer pinning at stable seams (public API, HTTP contract), so internal restructuring does not break them.
For web servers, a recorded set of request/response pairs against the real handler stack (with a fixed clock/IDs) is an effective cheap net. For C/C++, record outputs for a corpus of inputs, including fuzz-found inputs, and run under sanitizers.

## 3. During and after a refactor
- Rule: **a refactor changes structure, not behavior**, so behavior tests should pass **unchanged**. If a test must change in a refactor, it was coupled to implementation (note this as a finding and rewrite it to assert behavior) or the refactor changed behavior (stop and investigate).
- Keep refactor commits free of test-assertion changes; mechanical edits (renames, import paths) are reviewed separately.
- Re-run the full fast suite, plus integration tests, plus race detector/sanitizers; compare with the pre-refactor run (same pass list).
- Compare public contract artifacts before and after: OpenAPI spec, exported function signatures, C headers, JSON field names, DB schema.
- Compare what functions require and guarantee, even when signatures did not change. Requiring **more** (rejecting an input that used to be accepted) or guaranteeing **less** (returning null or a negative where callers never got one) breaks callers. The opposite directions are safe. The same applies to a subclass or a new implementation of an interface.
- If mutation testing is available, run it on the refactored area and confirm the score did not drop.

## 4. Bug fixes always leave a regression test
For each bug fix, require a test that **fails on the old code and passes on the new**: write/see it fail first (red), then the fix (green). Name it after the symptom or issue ID. Check that it reproduces the real cause and not just the one input that was reported (add the neighboring boundary cases). A bug fix without such a test is a Major finding.

## 5. API and contract regression
- Backend: tests (or generated checks) that lock response shapes, status codes, and error formats; OpenAPI diff tooling (e.g. oasdiff) or consumer-driven contract tests (Pact) between the backend and its clients for breaking changes.
- Database: migration tests (apply on a copy with representative data, then run the integration suite); down/rollback if used.
- C/C++: ABI/API checks for shared libraries (e.g. `abidiff`), headers compile in C and C++ consumers.
- Config and feature flags: tests for default values; changed defaults are behavior changes.

## 6. Mutation testing and CI gates
- Mutation testing measures whether tests detect injected bugs: Go (`gremlins`, `go-mutesting`), JS/TS/Vue (Stryker), C/C++ (`mull`). Use on Critical/High modules, not the whole repo (slow); target survivors on boundaries and conditions. Treat the score as a guide, and inspect surviving mutants for what they reveal.
- CI gates that protect against silent weakening: tests required to pass before merge; no new skipped tests without an issue link; coverage on changed lines (not just total); race detector/sanitizer jobs; flaky-test quarantine with an owner and deadline; CODEOWNERS or required review for changes to test files and snapshots.
- Property-based tests (Go `rapid`/`gopter`, `fast-check` for JS, RapidCheck for C++) for invariants (round-trip encode/decode, idempotency, sorted output, "never panics"), which catch behavior drift that example tests miss.

## 7. Refactor safety checklist (include in the report when a refactor is involved)
- [ ] Behavior to preserve is identified and each Critical/High item is pinned by a test that passes on the unchanged code.
- [ ] Pinning tests were committed before the refactor.
- [ ] No test assertions were weakened, skipped, or deleted in the refactor.
- [ ] Fast suite, integration suite, race/sanitizer runs pass; same set of tests as before.
- [ ] Public contracts (API spec, headers, schema, config defaults) are unchanged or intentionally changed and reviewed.
- [ ] Any behavior change is listed, confirmed by the user, and covered by an updated requirement-based test.
