# Lending Library Demo — architecture

How we build, and **why** each rule exists. The rules themselves are in the `CLAUDE.md` files; this
guide is the reasoning behind them. Each section below is linked from an instruction file.

## 1. Overview

One Python package, `src/library`, with no layers: `catalogue.py` (FSD §3) and `loans.py` (§4, §5) hold
the rules, and `errors.py` the one error they raise. *Why:* the demo exists to show the Book, so the code
is as small as it can be while still having rules worth checking.

## 2. Where classes live

A module per FSD area: the catalogue in `catalogue.py`; members, loans and fees in `loans.py`. A new area
(the overdue report, §6) gets its own module.

## 6. Database

None: the data lives in memory, in the `Catalogue` and `Library` objects.

## 7. CQRS and the dispatcher

Not used: each rule is a method on the object that owns the data.

## 8. Auditing

Not used: the demo keeps no history beyond each loan's dates.

## 9. Errors and results

A rule the FSD states raises `RuleError` carrying the FSD's exact message. Anything else that goes wrong
is a bug, and a defect in `docs/defects.md`.

## 10. Cross-cutting decisions

Money is `Decimal`, never `float`, so a fee of 0.50 a day adds up exactly.

### External side effects (email and HTTP)

None: the demo sends nothing.

### LINQ method syntax and correlated subqueries

Not applicable: no database and no .NET.

### When to take a library, and when not to

Only the standard library in the app; pytest for the tests.

## 11. Testing

One test file per module in `tests/unit/`, a test per FSD rule, named for the rule.

## 12. Adding a new feature

Start a plan with `/book:plan`, list its tests with `/book:fact-check before-build`, build, then
`/book:self-review` and `/book:commit`. Add the feature's rows to its requirements register.

## 13. Naming

Names follow the FSD's words: book, member, loan, late fee.

## 14. What not to build

A server, a database or a user interface: the FSD does not ask for one in V1.

## Known trade-offs

- **The data is lost when the program ends.** Acceptable for a demo; a real library would need storage.
