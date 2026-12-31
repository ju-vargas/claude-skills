# C and C++ test review guide

Detect from the build system: language and standard (`-std=c11`, `c++17`, ...), compiler and flags, test framework, how tests are registered (CTest, Make targets), sanitizer/coverage setup. Version-sensitive points are marked **[ver]**. Check the framework version actually in use; do not assume.

## Contents
1. Frameworks
2. What makes C/C++ tests different
3. Review checklist
4. Making code testable
5. Tooling to demand
6. Commands to run
7. Common findings

## 1. Frameworks
- **C++**: GoogleTest/GoogleMock, Catch2, doctest. **[ver]** Catch2 v2 is single-header; v3 is a compiled library with different includes and some changed macros. Recent GoogleTest releases require a newer C++ standard (C++17); check what the project builds with.
- **C**: Unity (+ CMock/fff), CMocka, Check, Criterion. Plain `assert()` scripts are weak: they vanish under `NDEBUG` and report poorly.
- **Registration/running**: CTest (`add_test`, `gtest_discover_tests`, labels). Tests not registered with the runner silently never run; verify every test source is actually built and executed.

## 2. What makes C/C++ tests different
- Many bugs are **memory and undefined behavior**: out-of-bounds, use-after-free, leaks, uninitialized reads, signed overflow, data races, double free. A green test without sanitizers says little about these.
- Behavior can differ by **compiler, optimization level, and platform** (UB, struct padding, endianness, `char` signedness, integer widths). Tests that pass only at `-O0` can hide UB.
- **Global/static state** in C leaks between tests; one test can change the result of another.
- Error handling is by return codes/`errno`/out-parameters: easy to ignore in code and in tests.
- Seams are not free (no reflection, no interfaces by default) so over-mocking or untestable code is common.

## 3. Review checklist
- Each test checks **return code and output/state** (including out-parameters, buffer contents, length/NUL termination, ownership transfer), not just "did not crash".
- **Boundaries** are central: zero length, length 1, exactly the buffer size, size+1, `SIZE_MAX`/`INT_MAX`/`INT_MIN`, negative values passed to unsigned parameters, NULL pointers for every pointer parameter that could be NULL, empty strings, strings without terminator or with embedded NUL, unaligned input, very large allocations, allocation failure paths (inject `malloc` failure).
- **Error paths**: every documented error code is produced and leaves outputs and resources in a defined state (no leaks, no half-initialized object, no double free on the cleanup path).
- **Resource lifetime**: create/destroy pairs, ownership rules, and repeated init/teardown are tested; run under ASan/LSan to prove no leaks or invalid access. In C++ also check RAII, move/copy semantics, exception safety (strong/basic guarantee) where the API promises it.
- **Parsers/decoders and anything fed untrusted bytes**: need a fuzz target and malformed-input tests (truncated, oversized, wrong length fields, invalid encodings).
- **Concurrency**: thread-safe code has tests run under ThreadSanitizer; assertions do not depend on thread timing (use latches/condition variables, not sleeps).
- **Public header contract / ABI** stability where libraries are consumed by others: struct layouts, symbol exports, version macros.
- Parameterized tests (`TEST_P`, `TYPED_TEST`, Catch2 `GENERATE`, table loops in C) used for equivalence classes; no copy-pasted near-identical tests.
- GoogleTest: `ASSERT_*` when continuing would crash or be meaningless (e.g. null pointer before dereference), `EXPECT_*` otherwise. Death tests (`EXPECT_DEATH`) only for documented fatal contracts.
- Floating point: compare with tolerance (`EXPECT_NEAR`, `Approx`), never `==`, unless exact by design.
- Mocks (GoogleMock/CMocka/fff) at real boundaries only; `EXPECT_CALL` ordering and counts asserted only when they are the contract. Over-specified `StrictMock` use is an implementation-coupling smell.

## 4. Making code testable (suggest, do not force)
- Separate pure logic from I/O so logic can be tested without sockets/files/time.
- **C seams**: function-pointer tables or structs of callbacks passed in; link-time substitution (separate object for the test build; `ld --wrap`); keep module state in an explicit context struct (`ctx_create/ctx_destroy`) instead of file-level statics.
- **C++ seams**: constructor injection of interfaces/templates, clock and random source abstractions, avoiding singletons.
- If global state is unavoidable, run each test in its own process (CTest does this per registered test) or reset the state in setup/teardown.

## 5. Tooling to demand
- **Sanitizers in the test build** (Clang/GCC): `-fsanitize=address,undefined -fno-omit-frame-pointer -g` as a standard CI job; a separate `-fsanitize=thread` job for concurrent code (cannot be combined with ASan); MSan (Clang, needs instrumented dependencies) for uninitialized reads when relevant. Valgrind is an alternative where sanitizers are unavailable.
- **Warnings as part of testing**: `-Wall -Wextra` (and `-Werror` in CI) for production and test code; static analysis (`clang-tidy`, `cppcheck`, compiler analyzers) as a complement; they find classes of bugs tests rarely do.
- **Fuzzing**: libFuzzer (`-fsanitize=fuzzer`) or AFL++ for parsers and protocol code, with a checked-in seed corpus and regression inputs kept as ordinary tests.
- **Coverage**: gcov/lcov/gcovr (`--coverage`) or LLVM (`-fprofile-instr-generate -fcoverage-mapping` + `llvm-cov`). Branch coverage on error paths is more informative than line coverage.
- Build the test suite with at least two optimization levels (`-O0` and the release level) in CI to expose UB-dependent behavior.
- Deterministic builds/tests: no reliance on uninitialized memory, pointer values, hash order, or wall-clock time.

## 6. Commands to run (respect config `commands.*` and `allow_running`)
```
cmake -S . -B build-asan -DCMAKE_BUILD_TYPE=Debug \
  -DCMAKE_C_FLAGS="-fsanitize=address,undefined -fno-omit-frame-pointer" \
  -DCMAKE_CXX_FLAGS="-fsanitize=address,undefined -fno-omit-frame-pointer"
cmake --build build-asan && ctest --test-dir build-asan --output-on-failure
ctest --test-dir build-asan --schedule-random --repeat until-fail:5   # order and flakiness
```
Adapt to Make/Meson as detected. For concurrent code repeat with `-fsanitize=thread` in a separate build directory.

## 7. Common findings
- Tests pass but no sanitizer job exists, so memory errors are unobserved.
- Only the happy path and a couple of values; no NULL/zero/max/overflow cases.
- Return codes ignored in test setup or asserts only on "not crashed".
- Static/global state shared between tests; order-dependent results.
- Test source not registered in CMake/Make, so it never runs.
- Over-mocked C++ classes verifying call sequences.
- `assert()` used as the check (disabled by `NDEBUG`).
- Floating-point equality; locale/timezone/endianness assumptions.
- No fuzz target or malformed-input tests for a parser of untrusted data.
