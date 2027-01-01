# Test review principles and checklist

## Contents
1. The five TDD priorities, as review questions
2. Suite-level checklist
3. Test-level checklist
4. Test doubles and design feedback
5. Smell catalog
6. Failure modes specific to AI-generated tests
7. Quick glossary

## 1. The five TDD priorities, as review questions

1. **Business risk and impact.** Which behaviors would hurt most if broken (money, data, security, legal, many users, silent failures)? Are those the best-tested ones? Heavy tests on trivial code with thin tests on the billing rule is the classic inversion.
2. **Clear behavior and requirements.** Does each test state a requirement a stakeholder would recognize ("expired coupons are rejected")? If the requirement is unclear, the test must not pretend otherwise; flag it and ask.
3. **Test quality.** Reliable (no missed bugs, no false alarms), readable (name + failure message explain what broke without opening the code), sustainable (survives refactoring that preserves behavior).
4. **Rapid feedback and automation.** Unit tests run in milliseconds and without network, disk, clock, or sleeps; the whole fast suite runs on every change locally and in CI; slow tests are separated (build tags, `-short`, separate CI stage) rather than mixed in.
5. **Appropriate scope.** TDD fits well-defined units and contracts. Integration, acceptance, and regression tests cover what units cannot: wiring, real databases, serialization, auth middleware, deployment config, end-to-end critical flows.

## 2. Suite-level checklist

- **Risk alignment**: every Critical/High behavior has at least one test that would fail if that behavior broke (check by mutation thinking, not by coverage percentage).
- **Pyramid shape**: many fast unit tests, fewer integration tests, very few E2E tests. An inverted pyramid (mostly E2E, few units) means slow feedback and hard-to-diagnose failures. The permutations of a business rule live in **one** place; repeating them across layers multiplies maintenance cost without adding confidence. A representative case in a larger test is not a duplicate if it can catch something the unit tests cannot (wiring, rules combined). The shape is a default, not a law: code that is mostly SQL or calls between services may deserve more integration tests than unit tests.
- **Contracts covered at boundaries**: HTTP API shape and status codes, DB schema/migrations/queries, message formats, public C headers/ABI, frontend-to-API calls.
- **Failure paths exist**: validation errors, not-found, conflict, unauthorized/forbidden, timeouts, dependency failures, partial failures, cancellation.
- **Determinism**: no dependence on wall-clock time, random seeds, map/hash iteration order, network, test order, machine speed, or leftover state.
- **Speed budget**: unit suite fast enough to run constantly (config `thresholds`). Report the slowest tests.
- **Automation**: one documented command runs the suite; CI runs it (with race detector/sanitizers where relevant); failing tests block merges.
- **Coverage as a clue, not a goal**: use it to find untested code, never as proof of quality. High coverage with weak assertions is worth nothing. Coverage dropping in a PR is a signal to look, not a verdict.
  - For each uncovered piece ask why it was missed (a mistake, a silent requirement, code with a technical reason to exist) and whether it deserves a test. A conscious "no" is a valid answer.
  - Judge by **branches**, not lines. For a complex condition that cannot be simplified, ask for condition + branch coverage, or MC/DC when it is critical: each condition shown to change the outcome on its own, usually about N + 1 tests for N conditions.
  - Full coverage does not close the question: cases that run the same lines with different meaning are invisible to it. Compare with the cases derived from the requirement.

## 3. Test-level checklist

**What it checks**
- Verifies **observable behavior** (return values, persisted state, emitted events, HTTP response, calls to external contracts), not private functions, call order, internal fields, or log text.
- Would still pass after a behavior-preserving refactor (rename, split a function, change data structure). If it would not, it is coupled to implementation: false alarm waiting to happen.
- Assertion is **specific enough to fail when wrong**: exact value/status/error type instead of "no error", "not nil", "length > 0", "does not panic". Asserts on the error's meaning (type/code/message contract), not only its presence.
- Assertions are **complete**: everything the operation should change is checked (if it sets the price *and* the tax, both). Several assertions about one behavior are fine.
- Tests one behavior; the name states scenario and expected outcome (`rejects_expired_coupon`, `TestTransfer_InsufficientFunds_ReturnsError`).

**Input space**
- **Equivalence classes**: inputs the code treats identically are represented once. Ten cases that all exercise "valid positive amount" is one test plus noise. Take the partitions from the requirement first (valid/invalid, each role, each state, each class of output), then read the code for extra ones (a branch nobody mentioned), and check each has a representative.
- **Boundaries**: for an inequality, test the value in the condition and its closest neighbor on the other side (`x >= 10`: 10 and 9); for an equality, the value and both neighbors. A third point on an inequality is optional, so do not report it as missing. Loops: zero, one, and many iterations. Candidates: min/max, 0, 1, -1, empty string/list/map, single element, very long input, nil/NULL, max integer and overflow, Unicode, whitespace-only, duplicates, first/last element, off-by-one on loops and slices/buffers.
- **Happy and exception paths**: primary flow succeeds with correct results *and* each documented failure produces the correct error and leaves state unchanged (no partial writes). Each invalid input is tested alone: with two at once, you cannot tell which one was rejected.
- **Property-based tests**: suggest them when the input space is large, the order of calls matters, or the examples do not inspire confidence; they complement examples. When reviewing one, check that the limits are stated exactly (the tool only tries the edges you declare) and that every partition is generated often enough (random triples are rarely valid triangles).

**Isolation (FIRST)**
- **F**ast, **I**ndependent (own setup, any order, can run alone and in parallel), **R**epeatable (same result everywhere, every time), **S**elf-validating (pass/fail without human inspection), **T**imely (written alongside or before the code, not months later).
- No shared mutable globals, no reliance on a previous test's data, no leaking goroutines/threads/processes/temp files, cleanup registered at setup time.

**Readability**
- Arrange / Act / Assert is visible. Test data shows only the fields that matter to the scenario (builders/factories over 40-line literals). No logic (loops, ifs, computing the expected value with the same algorithm) inside the test: expected values are literals that a human can verify. A short expression over the test's own literals (`amount * rate`) that explains where the number comes from is acceptable.
- A failure message says what was expected vs got.

## 4. Test doubles and design feedback

- **Fake (in-memory working implementation), stub (canned answers), spy/mock (records calls)**. Prefer fakes and stubs; use mocks sparingly.
- Replace only things that are slow, nondeterministic, costly, or outside your control: network calls to third parties, clock, randomness, filesystem when relevant, payment providers, email.
- **Do not mock what you own and can run cheaply** (your own domain logic, your own DB in an integration test). A test with the database mocked cannot detect wrong SQL, missing migrations, transaction bugs, or constraint violations.
- A test whose assertions are mostly `mock.AssertCalled(...)` checks *how* the code works, not *what* it achieves; it breaks on every refactor and passes when the real wiring is broken. Acceptable when the interaction **is** the contract (e.g. "an email must be sent exactly once").
- **Stub queries, verify commands.** A query only feeds the code, so verifying it is over-specification. A command changes the outside world, so it is worth verifying.
- **Check the argument.** `verify(send(any()))` as the only check proves that something was sent, not that it was right.
- **A double must respect the real contract**, including errors, nulls and empty results. If the real class changes and the double does not, tests pass and production fails. Fakes drift too.
- **Every doubled infrastructure class** (repository, API client) needs its own integration test. If there is none, report it: nothing checks the real one.
- **Do not double a third-party library directly.** Wrap it, double the wrapper, and test the wrapper against the real library. For HTTP services, faking at the network boundary (MSW, `httptest`) is equally valid; where a stack guide recommends it, follow the guide.

### When the test is hard to write
Pain in a test is often feedback on the production code. Report the cause under "Design feedback" in the report, as a suggestion: these are symptoms, not proof.

| Sign in the tests | Suspect | Direction |
|---|---|---|
| Mock setup longer than the test, many doubles for one class | High coupling | Split the class, or separate rules from infrastructure |
| A spy or argument captor is needed to see a result the method could simply return (capturing what a real command sent, such as an email, is fine) | Low observability | Return the result, or add a simple query method |
| Private method tested directly | The behavior belongs elsewhere | Extract it, test it through a public interface |
| The suite of one class never stops growing | Low cohesion | One class or function per rule |
| Dependency, clock or connection created inside the method | No control | Receive it from outside |

## 5. Smell catalog (name -> why it hurts -> typical fix)

| Smell | Problem | Fix |
|---|---|---|
| Tautology (expected value computed by the same logic) | Passes even if logic is wrong | Hard-code expected literals derived from the requirement (a simple `amount * rate` over the test's own literals is not this smell) |
| Assertion-free / weak-assertion test | Raises coverage, catches nothing | Assert the specific outcome |
| Test mirrors implementation | Breaks on refactor, locks in bugs | Assert behavior via public interface |
| Over-mocking | Passes with broken wiring | Use fakes or a real dependency at integration level |
| Giant test / many unrelated asserts | Failure is undiagnosable | One behavior per test (table-driven/parameterized for classes) |
| Redundant cases | Cost without confidence | One per equivalence class + boundaries |
| Shared state / order dependence | Flaky, cannot parallelize | Per-test setup, cleanup, no globals |
| `sleep` / real time / real network | Slow and flaky | Inject clock; wait on conditions/events with timeouts |
| Conditional logic or loops in test body | Test can be wrong itself | Data-driven cases with literals |
| Snapshot/golden of everything | Reviewers rubber-stamp updates, bugs get baked in | Small targeted snapshots; review diffs deliberately |
| Commented-out / skipped / `xit` / `DISABLED_` tests | Hidden missing coverage | Fix, delete with reason, or track as an issue |
| Testing trivial code (getters, framework behavior) | Maintenance with no protection | Remove |
| Same rule permutations at unit + integration + E2E | Triple maintenance | Keep the permutations at the lowest level that proves them; at most a representative case above |
| Unclear name (`TestFoo2`, `test_works`) | Failure tells nothing | Scenario + expected outcome |
| Ignored errors in test setup | Test passes against broken setup | Fail fast on setup errors |

## 6. Failure modes specific to AI-generated tests

AI tools write plausible, green, confident-looking tests. Check for these deliberately:

1. **Reads the implementation, then asserts what it does.** Bugs become "expected behavior". Ask: where did the expected value come from, the requirement or the code?
2. **Happy-path bias.** Many variations of success, few or no failures, boundaries, or invalid states.
3. **Weak assertions**: only `err == nil`, `not.toBeNull()`, `toBeDefined()`, `assert result` truthiness, status 200 without checking the body.
4. **Mock everything.** Dependencies mocked until the test proves only that mocks were called in the order the code calls them.
5. **Coverage padding.** Executes lines without verifying outcomes.
6. **Near-duplicate cases** (ten similar inputs, one equivalence class) that look thorough.
7. **Invented requirements**: asserts specific error strings, ordering, or defaults nobody specified.
8. **Tests changed to make a refactor "pass"**: expected values edited, assertions removed, cases deleted, `skip` added, tolerances widened. Always inspect test diffs in AI-authored changes.
9. **Hallucinated APIs or wrong library idioms** that compile but test nothing (e.g. an async assertion that is never awaited, a Go subtest that captures a loop variable under an old Go version, a `defer` in a loop).
10. **Snapshot overuse** because it is the cheapest way to make a test "pass".
11. **Missing negative authorization cases** (user A accessing user B's resource, role escalation) in web handlers.
12. **Time, randomness, and concurrency left uncontrolled**, producing intermittent failures later.

## 7. Quick glossary (for teaching notes)

- **Unit test**: exercises one small piece of logic in isolation, fast, no I/O.
- **Integration test**: exercises several real components together (handler + DB, frontend + API), checking they cooperate.
- **E2E / acceptance test**: drives the whole system like a user; slow, few, only for critical journeys.
- **Equivalence class**: a set of inputs the code treats the same way.
- **Boundary value**: input at the edge between classes, where off-by-one bugs live.
- **Test double**: any stand-in for a real dependency (fake, stub, mock, spy).
- **Characterization test**: pins down what code *currently* does so a refactor can be checked; says nothing about whether the behavior is correct.
- **Regression test**: guards against a previously fixed bug or previously working behavior breaking again.
- **Flaky test**: sometimes passes, sometimes fails with no code change.
- **Mutation testing**: automatically injects small bugs and checks whether tests fail; surviving mutants reveal weak tests.
- **Contract test**: verifies an interface (API shape, message format) that two components agree on.
