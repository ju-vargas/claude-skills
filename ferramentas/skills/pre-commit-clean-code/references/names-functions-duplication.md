# Names, functions and duplication: exceptions and how to apply

## Contents
- Exceptions by language
- Choosing the cure for duplication
- Applying suggestions

## Exceptions by language

The rules in SKILL.md come from object-oriented code. Before reporting, check whether the "problem" is a convention of the language.

### C and firmware
- Output parameters with an error code as the return value (`esp_err_t read(uint8_t *out)`) are the idiom, not [F2].
- A module prefix (`uart_init`, `HAL_...`) replaces the namespace the language does not have. Don't suggest removing it.
- Names of registers, pins and protocol fields follow the datasheet, even when cryptic.
- An interrupt handler or a time-critical path may avoid extraction on purpose. Say so in the suggestion if you still think it is worth it.
- Moving a `volatile` access, or code between barriers or critical sections, changes behavior.

### Go
- Short names for receivers and small scopes (`r`, `ctx`, `err`, `tt`) are the convention.
- Repeated `if err != nil` is not duplication.
- `GetX` for a simple accessor: the convention is `X`.
- Table-driven tests are long and linear. That is fine.

### Rust
- A `match` over an enum in several places is idiomatic, because the compiler checks that it is exhaustive. Report it only when the *same rule* is repeated.
- `new`, `into_`, `as_`, `to_` and `try_` have fixed meanings. A name that breaks them misleads.

### Python, JavaScript, TypeScript, Vue
- In a Vue component, look for logic that repeats an existing composable.
- Boolean keyword arguments (`sorted(x, reverse=True)`) are readable at the call. [F3] applies when the flag makes the function follow two different paths.

### SystemVerilog, VHDL
- Suffixes and prefixes such as `_i`, `_o`, `_q`, `_d`, `_n`, `clk_`, `rst_`, `u_`, `gen_` carry direction, register or polarity. They are not useless encodings. Report only when the file itself is inconsistent.
- The number of ports of a module is not [F1]. A group of signals that always travels together may deserve an `interface` or a packed `struct`.
- Long `always_comb` blocks with a `case` for a state machine are normal. Look for mixed responsibilities instead: datapath and control in the same block, two independent machines in one.
- Repeated logic between instances: suggest `generate`, a parameter or a package function.
- Moving logic between modules or register stages can change timing, area and the result of equivalence checking. Say it in the suggestion.

### HLS (C++)
- Extracting a function creates a hierarchy level, which can change latency, II and resource sharing. Say it in the suggestion, and mention `#pragma HLS INLINE` when the goal is only readability.
- A label on a loop is used by the reports and directives. It is not a decoration.

## Choosing the cure for duplication

| Form | Suggestion |
|---|---|
| Same block in two or more places | Extract a function and use it in all of them |
| New function equal to an existing one | Use the existing one, delete the new one |
| Existing one *almost* does it | Extend it only if the result still does one thing. Adding a boolean parameter to serve two callers trades [G5] for [F3] |
| Same steps, one step different | Pass the different step as a function/parameter, or the language's equivalent |
| Same constant or rule in several places | One named constant or one function that owns the rule |
| Same `switch` over the same type in several functions | Gather the per-type behavior in one place. If new *operations* appear more often than new *types*, the repeated switch may be the better design |

If the fix needs a dependency between modules that did not exist, say so: it can cost more than the duplication.

## Applying suggestions

Only when the user asks, and only the ones they chose.

1. **Check that there are tests** covering the code, and that they pass before you start. If there are none, say so and offer to write one for the current behavior first. For a simple local rename, the compiler or type check is enough.
2. **Keep a copy** of the current files, separate from the copy made for pass 1.
3. **One suggestion at a time**, running the tests after each. If one breaks, undo it before going on.
4. **Order**: duplication, then functions, then names. Extracting often shows a better name.
5. **Renaming**: search for every use first, including strings, templates, configuration, scripts and documentation. Don't rename public symbols (exported functions, API fields, database columns, configuration keys, module ports) without confirming: code outside the repository may depend on them.
6. **When the new name says what the comment said, delete the comment** that was kept because of it.
7. **Stop when extracting would only restate the code.** More functions are not the goal.
8. In the summary, say what was applied, what the tests showed, and what was left out and why.
