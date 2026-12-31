# Load and performance testing assessment

Goal: decide whether load/performance testing is needed, and review any that exists. Performance tests are expensive to run and maintain, so recommend them where a capacity or latency failure would matter, not by reflex.

## Contents
1. Triage: is it needed?
2. Types of tests
3. Review checklist for existing load tests
4. Tooling
5. Language-specific notes
6. Reporting

## 1. Triage
**Needed now** if any: a stated SLO/SLA or latency target; expected traffic growth or a launch/promotion; known hot path (search, checkout, report generation); shared limited resources (DB connection pool, locks, queues, caches, file handles, worker pools); fan-out calls to other services; previous incidents of slowness/timeouts; resource-constrained deployment; real-time or embedded C/C++ with deadlines.
**Later**: moderate traffic, no SLO, simple CRUD; add a smoke load test before launch.
**Not needed**: internal low-traffic tools, scripts, prototypes. Say so briefly.
Always cheap and worthwhile: benchmarks for hot functions, the race detector/TSan, and checks for N+1 queries, missing indexes on filtered columns, unbounded result sets (pagination), unbounded memory growth, and missing timeouts.

## 2. Types of tests (name what is being asked)
- **Smoke**: tiny load to confirm the scenario works and the tooling is correct.
- **Load**: expected normal and peak traffic for a sustained period; verify latency percentiles and error rate against the SLO.
- **Stress**: increase beyond capacity to find the breaking point and see how it fails (graceful degradation vs. crash/corruption).
- **Spike**: sudden surge, then recovery.
- **Soak/endurance**: hours-long run at moderate load to find leaks (memory, goroutines/threads, connections, file descriptors) and slow degradation.
- **Micro-benchmarks**: single function/query performance, used for regression budgets.

## 3. Review checklist for existing load tests
- States an explicit **goal and pass/fail criteria** (e.g. p95 < 300 ms, p99 < 800 ms, error rate < 0.1% at N requests/s). Without thresholds it is a demo, not a test.
- Models **realistic traffic**: mix of endpoints, think time, authenticated sessions, realistic payload sizes and data distribution (not the same record repeated, which is all cache hits).
- Measures **percentiles** (p50/p95/p99) and error rates, not averages alone; avoids coordinated omission (open-model arrival rates, e.g. k6 `constant-arrival-rate`, rather than a fixed number of waiting clients, when measuring latency under load).
- Runs against an environment **comparable to production** (same DB engine/size class, config, network), with seeded data of realistic volume; never against production without explicit controls, and never against third-party services.
- Observes the system under test (CPU, memory, GC, DB metrics, connection pools, queue depth) so a failure can be diagnosed; the load generator itself is not the bottleneck.
- Warm-up excluded; results repeatable; run in a scheduled/pre-release pipeline, not on every commit; trend tracked over time.
- Test data created and cleaned up without polluting shared systems.

## 4. Tooling
- HTTP: k6 (scriptable, thresholds built in), vegeta, hey, wrk/wrk2, Locust, Gatling. Pick what the team can maintain; keep scripts in the repo.
- Go: `testing` benchmarks (`go test -bench . -benchmem`), `benchstat` for comparing runs, `pprof` (CPU/heap/goroutine/mutex profiles) and `go test -race`.
- Database: `EXPLAIN (ANALYZE)` on critical queries with realistic data volume.
- C/C++: Google Benchmark or Catch2 benchmarks, `perf`, Valgrind (callgrind/massif), sanitizers for leaks; pin CPU frequency/affinity for stable measurements.
- Frontend: Lighthouse / Web Vitals budgets for page performance; bundle-size budgets.

## 5. Language-specific notes
- **Go servers**: check for missing server/client timeouts, unbounded goroutine creation, `http.Client` without timeout or connection reuse, unbounded request bodies, DB pool sizing (`SetMaxOpenConns`), and context propagation for cancellation.
- **Benchmarks (Go)**: use realistic inputs, prevent dead-code elimination by consuming results, reset timers after setup; `b.Loop()` in Go 1.24+ handles several pitfalls.
- **C/C++**: benchmark builds must use release optimization flags; compare against a baseline; watch for allocation counts, cache behavior, lock contention.

## 6. Reporting
State: needed now / later / not needed, and why; which scenarios and SLOs would be worth testing first (usually the highest-traffic and highest-revenue endpoints); and which cheap checks (benchmarks, race detector, query plans, timeouts) to add immediately. If a load test exists, list gaps against section 3.
