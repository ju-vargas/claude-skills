# Go test review guide (web servers)

Check `go.mod` (`go` directive and toolchain) first; version-sensitive points are marked **[ver]**. Verify uncertain version claims against the project's Go version before reporting them.

## Contents
1. Idioms to expect
2. Version-sensitive points
3. HTTP server specifics
4. Database and integration
5. Concurrency and flakiness
6. Commands to run
7. Common findings

## 1. Idioms to expect
- **Table-driven tests with `t.Run`** for equivalence classes and boundaries: each case has a descriptive `name`, inputs, and expected output literals. Flag tables that mix unrelated behaviors or compute expectations with logic.
- **`t.Helper()`** in assertion/setup helpers so failures point at the caller. **`t.Cleanup`** for teardown; **`t.TempDir()`** for files; **`t.Setenv`** for env vars (never `os.Setenv` without restore).
- Failure messages state got vs want: `t.Errorf("Transfer() = %v, want %v", got, want)`. Use `t.Fatalf` only when continuing makes no sense (setup failed).
- Compare with `cmp.Diff` (go-cmp) or testify's `require`/`assert`; either is fine, but `require` for preconditions and error checks that guard later lines. Flag `assert.NoError` followed by dereferencing a possibly nil result.
- Check **errors meaningfully**: `errors.Is` / `errors.As` against sentinel/typed errors, not `err != nil` alone and not string matching of messages unless the message is the contract.
- **Interfaces defined at the consumer** are the natural seams for fakes. Hand-written fakes are usually clearer than generated mocks; generated mocks (gomock, mockery) are fine at true boundaries.
- Inject a **clock** (`func() time.Time` or small interface) and ID/random sources; flag `time.Now()`, `time.Sleep`, `rand` unseeded inside logic under test.
- Package layout: `package foo_test` (black-box) preferred for behavior tests of the public API; `package foo` (white-box) only when needed. Heavy white-box tests are an implementation-coupling smell.
- Golden files: small, human-reviewed, with an explicit update flag; never auto-updated in CI.
- **Fuzzing** (`testing.F`, **[ver]** Go 1.18+) is high-value for parsers, decoders, and validators of untrusted input; seed corpus checked in under `testdata/fuzz`.

## 2. Version-sensitive points
- **[ver] Go < 1.22**: loop variables are shared across iterations. In table tests using `t.Parallel()` the case variable must be copied (`tc := tc`) or subtests may all run the last case, silently testing nothing useful. From Go 1.22 (only if go.mod says `go 1.22`+) each iteration has its own variable.
- **[ver] 1.22 `net/http.ServeMux`** supports method and path-wildcard patterns (`GET /items/{id}`). Handler tests that call the handler directly will not have path values unless set with `req.SetPathValue("id", ...)`; route through the mux to also test routing.
- **[ver] 1.20+** `-skip` flag exists; coverage for integration binaries via `go build -cover`.
- **[ver] 1.24+** `t.Context()`, `t.Chdir()`, `b.Loop()` available; benchmarks written with `for i := 0; i < b.N; i++` remain valid but `b.Loop` avoids common pitfalls.
- **[ver] 1.25+** `testing/synctest` is generally available (experimental in 1.24 behind `GOEXPERIMENT=synctest`) for deterministic tests of timers and goroutines; prefer it over sleeps where available.
- `t.Parallel()` and `t.Setenv` cannot be combined in the same test (it panics); flag attempts.

## 3. HTTP server specifics
- Use `net/http/httptest` (`NewRecorder` for handlers, `NewServer` for client/integration paths). Flag tests that bind fixed ports.
- Assert **status code, headers (Content-Type, Location, cache/security headers), and body** (decode JSON and compare fields; do not compare raw strings unless the format is the contract). A bare `StatusOK` check is a weak assertion.
- Cover: valid request, malformed JSON, missing/invalid fields, unknown fields if rejected, oversized body, wrong method, unauthenticated, unauthorized (other user's resource), not found, conflict, upstream failure mapped to the correct status.
- **Middleware** (auth, logging, recovery, rate limit, CORS, request IDs) tested both in isolation and in the real chain order; a panic in a handler must produce a 500, not crash the server.
- Context handling: cancelled/timed-out request contexts stop work and do not leak goroutines.
- Graceful shutdown and server timeouts (read/write/idle) have at least one test or a documented reason they do not.
- Request validation rules and authorization decisions belong in **unit tests** of the validator/policy; the handler test only needs to show they are wired in.

## 4. Database and integration
- Real database of the production engine for repository tests (containers). Flag `sqlmock` used to test business behavior; it only verifies that certain SQL strings were issued, which breaks on every query tweak and proves nothing about correctness. It is acceptable for narrow error-path checks.
- Tests run migrations from the real migration files.
- Isolation via per-test transaction rollback, per-test schema/database, or unique keys; `t.Cleanup` for teardown. `TestMain` for one-time container startup.
- Build tag or `-short` gating for slow tests: `//go:build integration`.
- Check for missing tests on transaction atomicity, unique-constraint conflicts, pagination boundaries (empty page, last page, page size 0/1/max), and NULL handling.

## 5. Concurrency and flakiness
- Run with **`-race`** in CI; code with goroutines, shared maps, caches, or global state without a race-detector run is a Major finding.
- Detect leaks with `goleak` (go.uber.org/goleak) where goroutines are started.
- Synchronize with channels, `sync.WaitGroup`, or `Eventually`-style polling with a deadline; fixed `time.Sleep` to "let goroutines finish" is a flaky-test smell.
- Map iteration order and `select` fairness are random; tests must not depend on them.
- Tests must not depend on the current directory, timezone, locale, or environment of the developer machine.

## 6. Commands to run (respect config `commands.*` and `allow_running`)
```
go vet ./...
go test ./...                                  # baseline
go test -race -shuffle=on -count=3 ./...       # reliability and order independence
go test -cover -coverprofile=cover.out ./... && go tool cover -func=cover.out
go test -run '^$' -fuzz='^FuzzParse$' -fuzztime=30s ./pkg   # one package and one Fuzz target per run
go test -tags=integration ./...                # when integration tests exist
govulncheck ./...                              # dependency vulnerabilities (security section)
```
`go test -cover` measures **statements**, not branches: an `if` without `else` shows as covered even if its false side never ran. Check the branches of Critical/High functions by reading.

Use `-v` or `-json` to find the slowest tests when speed is in question.

## 7. Common findings (Go + AI-generated)
- `assert.NoError(t, err)` is the only check on a function whose value matters.
- Table cases that are all the same equivalence class; missing zero/empty/max cases.
- `httptest` tests asserting only status 200.
- Missing "other user's data" authorization test on every ID-based endpoint.
- Hand-rolled mocks asserting call order of internal helpers.
- `t.Parallel()` with shared fixtures or loop-variable capture on Go < 1.22.
- Tests that read `time.Now()` or rely on `time.Sleep`.
- Tests skipped with `t.Skip()` without a tracked reason.
