# Integration testing review guide

## Contents
1. What integration tests are for
2. Review checklist
3. Dependencies: real, fake, or contract-tested
4. Data and state management
5. Speed and organization
6. When E2E is justified

## 1. What integration tests are for
They answer "do the real pieces work together?": handler + router + middleware + DB, repository + real SQL and migrations, service + message broker, frontend + API contract, C/C++ module + OS/files/sockets. They are **not** the place to re-verify business-rule permutations; that belongs in unit tests. Each integration test should cover a contract or a critical flow end to end through one seam.

## 2. Review checklist
- Does the test cross a **real boundary** that unit tests cannot (SQL, serialization, auth middleware, HTTP status/headers, transactions, file I/O)? If not, ask what bug it catches that the unit tests do not. Keep it when the behavior emerges from several real classes together (a document produced by a chain of steps, a parser feeding an evaluator); move it down when it only repeats the cases of one unit.
- Is it checking the **contract** (status code, response schema, headers, persisted rows, emitted event) rather than internal calls?
- Are there integration tests for the failure side of the contract: 400/401/403/404/409/422/500 mapping, DB constraint violations, timeouts, downstream outage?
- Authorization tested through the real middleware stack, including "other user's resource" and "no credentials" cases.
- Transactions and atomicity: failure midway leaves no partial writes.
- Migrations: tests run against the schema produced by the real migrations, not a hand-written copy that can drift.
- Queries: besides the boundaries of each `where` condition, check for no rows, NULL in filtered and returned columns, duplicates created by a `join`, at least two groups in a `group by`, and equal and different values in aggregates.
- Idempotency and concurrency of critical operations (double submit, retries) where relevant.
- No business-rule permutation tables here; one or two representative cases per rule at most.

## 3. Dependencies: real, fake, or contract-tested
- **Own database**: use the real engine (same type and major version as production), e.g. via containers (testcontainers, docker compose) rather than SQLite-for-Postgres or a mocked driver. Differences in types, locking, constraints, collation, and JSON handling hide bugs.
- **Third-party services** (payment, email, identity provider): fake at the HTTP boundary (local test server/recorded responses) and keep a small number of **contract checks** against the provider's sandbox outside the main CI path. Test your handling of their errors, timeouts, malformed and duplicate callbacks.
- **Time and randomness**: injected clock and seeded source, never real sleeps.
- Never point tests at shared, staging, or production resources, and never require real credentials in default runs.

## 4. Data and state management
- Each test creates the data it needs and cleans up (or runs in a rolled-back transaction, or in a uniquely named schema/database/temp dir). No reliance on seed data another test might change.
- Tests can run **in parallel and in random order**; unique identifiers per test avoid collisions.
- Fixtures show only fields relevant to the scenario; use builders.
- Teardown is registered at creation time and runs on failure too.
- Be suspicious of tests that pass only when the DB was freshly reset in a specific way.

## 5. Speed and organization
- Separate from the fast unit run: Go build tag (`//go:build integration`) or `-short` convention; Vitest/Jest project or directory; CTest label (`ctest -L integration`).
- Start expensive dependencies once per package/suite, not per test; isolate with transactions or per-test schemas.
- Track the slowest tests; set timeouts so a hung dependency fails the run instead of freezing CI.
- Wait on conditions (health checks, polling with a deadline), not fixed sleeps.

## 6. When E2E is justified
Reserve browser/full-stack E2E (e.g. Playwright, Cypress) for a handful of critical user journeys (sign-up/login, checkout/payment, core business workflow). They are slow and brittle, so never use them to test validation rules, formatting, or edge cases that a unit or component test can cover. Flag any E2E test whose scenario could be a component or API test.
