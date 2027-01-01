# Vue frontend test review guide

Detect from `package.json`/lockfile: Vue major version (2 vs 3), `@vue/test-utils` major version (1 for Vue 2, 2 for Vue 3), runner (Vitest or Jest), Testing Library usage, state (Pinia/Vuex), router, API mocking (MSW), E2E tool (Playwright/Cypress). Vue 2 is end-of-life; flag it as a risk only if relevant to the tests.

## Contents
1. What to test where
2. Component test checklist
3. Version and tooling notes
4. API/network handling
5. Async and flakiness
6. E2E scope
7. Common findings

## 1. What to test where
- **Pure logic** (composables, utilities, store actions/getters, validators, formatters): fast unit tests, no DOM. This is where business rules on the frontend belong. Do not retest the same rules through components.
- **Components**: test what the user sees and can do (rendered text, enabled/disabled controls, emitted events, navigation), through the component's public surface: props in, DOM and emitted events out.
- **Integration with the backend API**: verify the frontend's use of the API contract (request shape, handling of 4xx/5xx/timeouts, loading and empty states). Ideally against a shared contract (OpenAPI/JSON schema, or a few contract tests) so frontend and backend cannot drift apart silently.
- **E2E**: a few critical journeys only.

## 2. Component test checklist
- Queries by role/label/text (`getByRole`, `getByLabelText`, Testing Library style) rather than CSS classes, `data-` internals, or component structure; this doubles as an accessibility check. `data-testid` only when no accessible query exists.
- Interacts like a user (click, type, submit) and asserts the visible outcome. Flag tests that call `wrapper.vm.someMethod()`, read/modify internal `data`/refs, or assert on private state: they break on refactor and can pass while the UI is broken.
- Covers states, not only the happy render: loading, empty, error, disabled, validation messages, permission-dependent UI, long text/overflow-prone data, boundary values in forms (min/max length, empty, whitespace, special characters).
- Emitted events asserted with payloads (`wrapper.emitted()`), since they are the component's contract.
- `shallowMount` / stubbing child components isolates but can hide integration bugs; prefer `mount` with real children unless they are heavy or have side effects. Stubs of your own children should be deliberate.
- **Snapshot tests**: acceptable only for small, stable output. Large DOM snapshots get updated blindly and bake in bugs; flag them and replace with targeted assertions.
- Security-relevant: user-supplied content rendered via `v-html` (XSS risk) has a test or is removed; auth-dependent routes/guards have tests for unauthenticated and unauthorized users (but remember the real enforcement must be in the backend, and is tested there).

## 3. Version and tooling notes
- **Vue 3 + VTU 2**: `mount`/`shallowMount`, `await` interactions (`await wrapper.setValue(...)`, `await trigger('click')`), `flushPromises()` for pending promises; Composition API components tested via behavior, not `setup()` internals.
- **Vue 2 + VTU 1**: different APIs (`createLocalVue`, `propsData`, `mocks`, sync behavior differences). Do not suggest Vue 3 idioms for Vue 2 code and vice versa.
- **Vitest** (typical with Vite) vs **Jest**: mock APIs differ (`vi.fn`, `vi.mock` vs `jest.fn`, `jest.mock`); fake timers (`vi.useFakeTimers`) need cleanup (`vi.useRealTimers`) in `afterEach`.
- Pinia: use a fresh pinia per test (`createTestingPinia` or `setActivePinia(createPinia())` in `beforeEach`) so state does not leak between tests.
- Vue Router: use a real router with memory history for navigation behavior; mock only when route behavior is irrelevant.

## 4. API/network handling
- Prefer mocking at the network boundary (e.g. MSW) over mocking the API client module, so serialization, headers, and error handling are exercised.
- Required cases: success, validation error (422/400 with field errors displayed), 401 (redirect/re-login), 403, 404, 5xx, network failure/timeout, slow response (loading state), double submit.
- Do not hard-code a different response shape than the real backend returns; cross-check with the OpenAPI spec or the backend handler.

## 5. Async and flakiness
- Every async action is awaited (`await nextTick()`, `await flushPromises()`, `await screen.findBy...`); an un-awaited assertion passes vacuously.
- No real timers or arbitrary sleeps; use fake timers or wait-for conditions.
- Reset mocks/timers/DOM between tests (`afterEach`, `restoreAllMocks`); no cross-test shared module state.
- Randomness/dates (e.g. "today") injected or frozen.

## 6. E2E scope
Playwright/Cypress only for critical journeys against a production-like stack with seeded, isolated data. Use stable accessible locators, auto-waiting rather than fixed waits, trace/screenshot on failure, and test isolation (fresh state per test). When several tests touch the same page, suggest page objects: one class per page holding selectors and user actions, with the assertions kept in the test. Set up state through an API rather than by clicking through screens, unless those screens are the journey under test. Flag E2E tests that verify field validation or formatting.

## 7. Common findings
- Tests asserting on component internals or CSS classes.
- Large DOM snapshots updated without review.
- Un-awaited async assertions; `setTimeout` waits.
- Only the success response mocked; no error/loading/empty states.
- Same validation rule tested in unit, component, and E2E.
- Store state shared across tests.
- `v-html` with user data and no test or sanitization.
- Frontend API mocks that disagree with the real backend's responses.
