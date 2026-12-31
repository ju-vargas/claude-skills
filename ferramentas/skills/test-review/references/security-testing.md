# Security testing fundamentals

Scope: what a test review should check and recommend for security, with emphasis on web servers (Go + Vue) and memory-safety for C/C++. This is not a penetration test and not a substitute for a dedicated security review. Tests described here assert that **defenses hold** (negative tests); do not write weaponized exploits, and do not run scanners or attacks against systems the user does not own or has not authorized (especially anything deployed or shared). Run active tools only against local/test instances.

## Contents
1. Is security testing needed here? (triage)
2. Web server fundamentals with test ideas
3. Frontend (Vue) points
4. C/C++ points
5. Tooling by layer
6. What to report, and when to recommend a dedicated security skill

## 1. Triage
Security testing is **needed now** if any of these hold: network-exposed service; authentication, sessions, tokens, roles, or multi-tenant data; personal/financial/health data; file upload or download; parsing untrusted input (JSON, XML, images, archives, protocol bytes); payments; admin functions; C/C++ code that processes external data. For web servers this is almost always true. It is **later/lightweight** for internal one-off tools without sensitive data. Say which, and why.

## 2. Web server fundamentals (map to OWASP Top 10 / ASVS; check the current edition of the Top 10 and the project's ASVS level)

For each, check that a test exists, would fail if the defense were removed, and is placed at the right level.

- **Broken access control (highest priority)**: for every endpoint taking an ID, test that user A cannot read/modify/delete user B's resource (horizontal), a normal user cannot call admin endpoints (vertical), unauthenticated requests get 401, and forbidden requests get 403/404 consistently. Test through the real middleware chain. Also tenant isolation in queries, and mass assignment (client-sent fields like `role`, `is_admin`, `owner_id` are ignored).
- **Authentication and sessions**: wrong/expired/malformed/missing credentials; token signature and expiry enforced; algorithm confusion rejected (`none`, unexpected algorithms); logout/revocation; password reset and login flows not leaking whether an account exists; brute-force/rate limiting; secure cookie flags (`HttpOnly`, `Secure`, `SameSite`); password hashing uses a modern slow hash (not tested by value, reviewed in code).
- **Injection**: SQL queries parameterized (test with quote/comment payloads on every user-controlled field reaching a query, plus search/sort/filter parameters that build SQL fragments), OS command execution avoided or argument-escaped, template/header/log injection (newlines in headers and log fields).
- **Input validation**: type, length, range, format, encoding, unknown fields, oversized bodies, deeply nested JSON, wrong content types; allow-lists over deny-lists; limits enforced server-side regardless of the frontend.
- **Output handling / XSS**: untrusted data escaped by default; `Content-Type` and `X-Content-Type-Options` correct; CSP present where applicable.
- **CSRF / CORS**: state-changing endpoints protected when cookies are used for auth; CORS allow-list is explicit (no wildcard with credentials); test disallowed origins.
- **Path traversal and file handling**: `../`, absolute paths, symlinks, encoded separators; upload type/size limits, storage outside web root, generated filenames; zip-slip for archives.
- **SSRF and outbound requests**: user-supplied URLs validated (scheme, host allow-list, private/loopback ranges, redirects, DNS rebinding considerations).
- **Error handling and information leakage**: errors do not expose stack traces, SQL, internal paths, or secrets; consistent error shapes; secrets and tokens not logged (assert on captured logs in a test).
- **Transport and headers**: HTTPS/HSTS in non-dev configs, security headers present, server timeouts set (slowloris-type exposure), request body size limits.
- **Rate limiting and abuse**: login, password reset, expensive endpoints; test limits and recovery.
- **Business-logic abuse**: negative amounts, double-spend/replay, race conditions on balance/inventory/coupon use (concurrent requests in a test), skipping steps in multi-step flows, idempotency.
- **Dependencies and configuration**: known-vulnerable dependencies, default credentials, debug endpoints enabled in production config, secrets in the repo.

## 3. Frontend (Vue) points
The browser is untrusted: frontend checks are UX, never security. Check that sensitive rules are tested in the **backend**. Frontend-specific tests/reviews: no `v-html` with untrusted data (or sanitized), tokens not stored where XSS can read them without a conscious decision, no secrets in the bundle, route guards tested but never treated as authorization, error messages not leaking internals, dependency audit.

## 4. C/C++ points
Memory safety is the main security surface: buffer over/under-flow, use-after-free, double free, integer overflow in size calculations, format-string bugs, uninitialized memory, unsafe functions (`strcpy`, `sprintf`, `gets`), TOCTOU on files, signed/unsigned confusion. Required evidence: sanitizer-instrumented test runs, fuzz targets for every parser/decoder of external data, boundary tests at buffer limits, static analysis in CI, compiler hardening flags in the production build (stack protector, `_FORTIFY_SOURCE`, PIE, RELRO), and bounded APIs. See `c-cpp.md`.

## 5. Tooling by layer (recommend; run only if configured and safe)
- Go: `govulncheck ./...`, `gosec ./...`, `staticcheck`, `go vet`, Go fuzzing for parsers/validators, `-race`.
- Frontend/JS: `npm audit` / `pnpm audit` / `osv-scanner`, ESLint security rules, dependency pinning via lockfile.
- Cross-language: Semgrep or CodeQL (SAST), `osv-scanner`/Trivy for dependencies and containers, secret scanners (gitleaks, trufflehog).
- Running service: OWASP ZAP baseline scan against a local/test instance (DAST) for headers, cookies, obvious misconfigurations.
- C/C++: ASan/UBSan/TSan, libFuzzer/AFL++, `clang-tidy`/`cppcheck`/compiler analyzers, Valgrind.

## 6. Reporting
Report security as its own short section: needed / not needed (with reasons), which fundamentals already have tests, which are missing ranked by exploitability and impact (access control and injection first), and recommended tooling. Do not claim the system is "secure"; state what the tests demonstrate and what remains unverified.

Recommend a **dedicated security review** (the `security-review` skill covers pending changes, if available) when any of: custom cryptography or auth protocols, payments or regulated data, multi-tenant isolation at scale, complex file/archive/media parsing, public API with third-party integrations, a threat model is missing, or findings exceed the fundamentals above. A good dedicated skill would add threat modeling (STRIDE), secure design review, config/infrastructure review, and a reproducible vulnerability reporting process.
