# Python + pytest

Researched on 2026-12-31, for Python >=3.11 and pytest 8 (docs 8.3.x).

## Passes without testing
- Assertion inside `with pytest.raises(...)` after the raising line: never executed. Dedent it out of the block [1]
- `pytest.raises(Base)` also matches subclasses, so a broad type can hide the wrong error. Use the specific type, or check `excinfo.type` [1][2]
- `match=` uses `re.search`, so partial patterns match [2]
- `xfail` without `strict=True` (default is False): an unexpected pass does not fail the suite [1]
- Empty `parametrize` list: the test is skipped by default (`empty_parameter_set_mark`) [3]

## Isolation and flakiness
- Parameter values are passed without copying: mutating a list or dict affects later cases [3]
- Fixtures broader than `function` scope (the default) share state; clean up after `yield` [4]

## Not a problem in this stack
- Plain `assert` in test modules: pytest rewrites it to give detailed failure messages [2]

## Version-sensitive
- Nothing confirmed.

## Commands
- Run: `pytest`
- Random order: plugins `pytest-randomly` or `pytest-random-order` [5]
- Coverage (statements by default, `--branch` for branches): `coverage run --branch -m pytest`, then `coverage report` [6]

## Not confirmed
- Mutation testing (`mutmut`, `cosmic-ray`) and property-based testing (`hypothesis`): docs not checked.

## Sources
1. https://docs.pytest.org/en/8.3.x/reference/reference.html
2. https://docs.pytest.org/en/8.3.x/how-to/assert.html
3. https://docs.pytest.org/en/8.3.x/how-to/parametrize.html
4. https://docs.pytest.org/en/8.3.x/how-to/fixtures.html
5. https://docs.pytest.org/en/8.3.x/explanation/flaky.html
6. https://coverage.readthedocs.io/en/latest/branch.html
