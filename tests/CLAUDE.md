# Tests — rules for the tests

Loaded when you work in the tests folder. The Book's rules for tests come first, the same in every
project, imported from `.claude/book/`; this project's own follow them. The reasoning is in
[`docs/architecture.md`](../docs/architecture.md).

@../.claude/book/tests.md

# This project's own rules for its tests

## How tests are written

- pytest and its plain `assert`; a rule's refusal is `pytest.raises(RuleError, match="<the FSD's message>")`.
- There is no database, so no query counting: copy `tests/unit/test_loans.py`.

## Choosing what to run

- `python -m pytest` runs everything in under a second.
- `python -m pytest tests/unit/test_loans.py` runs one module.

## Rule tests

None yet: the Book's own checks in `devtools/checks/` are the rule tests.
