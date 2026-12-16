---
name: clean-code
description: Use when writing, changing, refactoring or reviewing code in any programming language, production code or tests, including quick fixes, demos, scripts and "just make it work" requests, and when someone asks for a light or non-pedantic review.
---

# Clean Code

Code is read far more than it is written. Every line you write or approve must read like well-written prose to a newcomer: intention-revealing names, small focused units, one level of abstraction per function, no duplication, no dead or speculative code.

**Scope:** every programming language, production code and test code. The rules are stated language-neutrally; the examples are Python. In another language, apply the same rule with that language's equivalent construct (a Python `dataclass` is a record, struct or value class elsewhere; `Decimal` is the language's exact decimal type) and follow the language's standard conventions (CC G24). The project's documented conventions (`CLAUDE.md`, `AGENTS.md`, `CONTEXT.md`, a style guide) win over these general rules.

**Sources**: *Clean Code* (Martin) **CC**, *Refactoring* 2nd ed. (Fowler) **RF**, *A Philosophy of Software Design* (Ousterhout) **PSD**, *The Pragmatic Programmer* 20th ed. (Hunt & Thomas) **PP**, *Code Complete* 2nd ed. (McConnell) **CCo**. Where the books disagree, the table under **Where the books disagree** decides. The complete rule catalogue is [rules.md](rules.md): the core rules of each book plus every named smell, heuristic and red flag. Read it when reviewing, and whenever a rule below is unclear.

**Violating the letter of these rules is violating their spirit.** Time pressure, "just a demo" and "nothing pedantic" do not lower the bar. Clean code is not slower to write; it is the same code with better names and seams.

## The first rule: name every step

**This rule outranks every other rule here.** A reader understands a function on the first pass, as plain English, without working anything out in their head. To get there, every step the code takes has a name.

1. **Name each intermediate result.** A sum, a count, a lookup or a converted value gets its own variable named for what it means in the domain (`cart_subtotal`, `has_items_in_cart`). It is never nested inside another expression, a condition or a `return`. (CC G19, RF *Extract Variable*)
2. **Name each condition.** A boolean with more than one clause is split into explaining variables, one per business fact (`account_in_good_standing`, `is_vip_member`), then combined under a name that states the decision (`is_eligible_for_discount`). An `if` tests names, never raw expressions: `if is_blank or is_on_no_page:` is fine, but three or more facts, or *and* mixed with *or*, get one name for the decision. A comparison or call counts as a clause. Prefer positive names and conditions (`is_valid`, not `is_not_invalid`). (CC G28, G29; RF *Decompose Conditional*)
3. **Guard clauses first.** Reject the cases you do not handle and return early. The main path then runs at the top level, unindented, to the end of the function. (RF *Replace Nested Conditional with Guard Clauses*, CCo)
4. **Name every literal that carries meaning.** Rates, thresholds, limits, sizes and labels are named constants, or named locals when one function uses them (`vip_discount_rate`, not `0.85`). Bare literals are allowed only for 0, 1, an empty string or collection, and values whose meaning is obvious where they appear. (CC G25)
5. **Each branch of a conditional expression is a name.** `vip_discount_rate if is_vip_member else standard_discount_rate`, never `total * 0.85 if user.tier == "VIP" else total * 0.90`. A branch may be a single call, never arithmetic or a chain. If a branch needs more, use a guard clause.
6. **Typed inputs, one source of truth.** Pass domain value types, not loose primitives. Derive a value from its source instead of also accepting it as a parameter: compute `cart_subtotal` from `items` rather than taking `cart_total` alongside `items`, where the two can disagree. Use exact types for exact values (an exact decimal type for money, never binary floating point). (RF *Replace Primitive with Object*, *Replace Parameter with Query*; CCo)
7. **Names say what, not how.** `calculate_discounted_total`, not `process_order`; `stock_count`, not `stock`; `item`, not `i`. (CC N1, G20)

```python
# Before: correct, but every line has to be decoded
def process_order(user, cart_total, items):
    if (
        user.is_active
        and not user.is_suspended
        and (cart_total > 100 or user.tier == "VIP")
        and len(items) > 0
        and all(i.stock > 0 for i in items)
    ):
        return cart_total * 0.85 if user.tier == "VIP" else cart_total * 0.90
    return None


# After: every step has a name, and the function reads as plain English
@dataclass(frozen=True)
class Item:
    name: str
    price: Decimal
    stock_count: int


@dataclass(frozen=True)
class User:
    name: str
    tier: str
    is_active: bool
    is_suspended: bool


def calculate_discounted_total(user: User, items: list[Item]) -> Decimal | None:
    cart_subtotal = sum((item.price for item in items), Decimal("0.00"))
    has_items_in_cart = len(items) > 0
    all_items_in_stock = all(item.stock_count > 0 for item in items)

    account_in_good_standing = user.is_active and not user.is_suspended
    discount_threshold = Decimal("100.00")
    exceeds_discount_threshold = cart_subtotal > discount_threshold
    is_vip_member = user.tier == "VIP"

    is_eligible_for_discount = (
        account_in_good_standing
        and has_items_in_cart
        and all_items_in_stock
        and (exceeds_discount_threshold or is_vip_member)
    )
    if not is_eligible_for_discount:
        return None

    vip_discount_rate = Decimal("0.15")
    standard_discount_rate = Decimal("0.10")
    applied_discount = vip_discount_rate if is_vip_member else standard_discount_rate
    discount_multiplier = Decimal("1.00") - applied_discount

    final_total = cart_subtotal * discount_multiplier
    return final_total.quantize(Decimal("0.01"))
```

The test: cover the right-hand sides and read only the names, top to bottom. If that tells the whole story of the function, the function passes.

Do not overdo it. A name that only repeats its expression (`items_length = len(items)`) adds nothing. Name the *meaning* (`has_items_in_cart`), and keep functions small and deep, as below.

## Where the books disagree

| Topic | Rule here |
|---|---|
| Function size | Small and focused (CC), but never *shallow* (PSD): a function earns its existence by hiding real work behind a simpler interface. Split by responsibility, never by line count, and never into one-line pass-throughs. |
| Comments | Code says *what*; comments say *why* and record what the code cannot (units, invariants, a non-obvious reason, an interface contract). A comment that restates the code is deleted. (CC ch. 4, PSD ch. 12–13) |
| Classes | Prefer deep modules with small interfaces (PSD) over many tiny classes; split a class when it has more than one reason to change (CC SRP), not to make it shorter. |
| Exceptions | Use exceptions rather than error codes (CC), and first try to define the error out of existence with an API that cannot be misused (PSD). |
| Multiple returns | Allowed and encouraged for guard clauses (RF, CCo); a single exit is not a goal. |

## The shape of readable code

A newcomer reads the file once, top to bottom, like a newspaper article, without jumping around or decoding a line twice. (CC ch. 5)

**File order (stepdown rule).**

1. Module or file comment: what the module is for, in one sentence.
2. Constants.
3. The headline: the public functions and types a caller uses, most important first.
4. Below each function, the private helpers it calls, in the order it calls them, each directly under its first caller.
5. Small private value types last, unless the language requires definition before use; then they go directly above their first user.

Whoever reads only the top of the file learns what the module does. Reading further down only adds detail.

**Line shape.** Each line states one idea:

- Give an intermediate result a name instead of nesting calls, indexing and conditionals in one expression.
- Use a plain loop or `if` when a one-line construct (comprehension, stream or query pipeline, chained conditional expression) needs more than one simple condition, a fallback on a falsy value, or a padding sentinel to work.
- Work with the domain objects themselves, not with lists of their indices.
- A function that tries one source and falls back to another says so with two named steps, not with an empty result the caller turns into a fallback.

```python
# Before: correct, but each line has to be decoded
section = outline[_latest_starting(outline, section_indices)].title if section_indices else None
chapter, section = _outline_chapter_and_section(outline, page) or _heading_chapter_and_section(headings)

# After: one idea per line, the story reads top-down
if chapter is None:
    return _chapter_and_section_from_headings(headings)
sections = _sections_open_on(page, chapter)
if not sections:
    return chapter.title, None
section = _last_to_start(sections)
return chapter.title, section.title
```

## While writing: the smells agents miss

Check each before you hand code over:

1. **Names.** No `Manager`, `Helper`, `Processor`, `Util`, `Data`, `Info`, `handle`, `process`, `do`, `res`, `tmp`, no one-letter names outside tiny loops. A name says what the thing *is* or *does* in the domain, and names every side effect (`get_or_create_session`, not `get_session`). (CC N1–N7)
2. **One meaning per name and constant.** Never reuse a constant or variable for a different idea because the value matches. (CC, CCo)
3. **Flag arguments.** A boolean that switches behaviour means two functions. Split them. (CC F3, G15)
4. **Command–query separation.** A function either changes state or returns information, not both. (CC, RF *Separate Query from Modifier*)
5. **Law of Demeter.** No train wrecks (`order.customer.address.country`, `a.b().c().d`). Ask the nearest object. (CC G36, RF *Message Chains*)
6. **One responsibility per unit.** Calculation, I/O and side effects live in separate units; the orchestrating function only wires them. Collaborators with side effects (database, network, clock, randomness) are passed in, not created inside or reached through globals, so construction is separate from use. (CC ch. 10–11, PSD)
7. **One level of abstraction per function.** Policy ("apply VAT") and mechanics (string slicing, dictionary lookups) live in different functions. (CC G6, G34)
8. **Errors.** No catch-all handler that returns null or a default; no null where a collection is expected; catch the narrowest error you can handle, and say what failed with which input. Release every resource you acquire, on every path. (CC ch. 7, PP *Finish What You Start*)
9. **Shared mutable state.** No module-level mutable data; under concurrency, shared data is confined, copied or protected, and the critical section is as small as possible. (CC ch. 13, PP *Shared State Is Incorrect State*)
10. **No dead or speculative code.** No commented-out code, unused parameters, "for later" hooks or pass-through wrappers. (RF *Speculative Generality*, *Remove Dead Code*)

## Test code

Test code is held to the same standard as production code: readability matters more in tests than anywhere else. (CC ch. 9)

1. **One concept per test**, named as a sentence stating the behaviour it proves (`test_bulk_order_gets_discount_before_vat`). Several asserts are fine when they check that one concept.
2. **Build, operate, check**: arrange the inputs, perform one action, assert the result, as three visible blocks.
3. **Domain-specific test language**: builders and helpers that hide construction noise (`a_line(quantity=12)`), so the test shows only the values that matter.
4. **F.I.R.S.T.**: fast, independent (no shared mutable fixtures, no order dependence), repeatable in any environment (no real clock, network or randomness), self-validating (pass or fail, no reading output), timely (written with the code).
5. **Name every expected value, worked out by hand.** An expected result is a named literal with a one-line comment showing how it was worked out. It is never computed by repeating the production formula, because a test that repeats the formula passes when the formula is wrong. Inputs that sit on a limit come from the production constant (`BULK_DISCOUNT_THRESHOLD - 1`).
6. **Cover boundaries and the neighbourhood of every bug**: test exactly at, just below and just above each threshold, and add more tests where one bug was found. (CC T5, T6)
7. **Never skip or silence a failing test** without recording the open question it raises. (CC T4)

```python
# Before: three concepts in one test, unexplained numbers
def test_invoice():
    assert invoice_total([Line("a", Decimal("10"), 12)]) == Decimal("136.80")
    assert invoice_total([Line("b", Decimal("5"), 1)]) == Decimal("6.00")
    with pytest.raises(ValueError):
        invoice_total([])


# After: one behaviour per test, each named for the rule it proves
def a_line(unit_price: str, quantity: int) -> Line:
    return Line(description="item", unit_price=Decimal(unit_price), quantity=quantity)


def test_bulk_order_gets_discount_before_vat():
    bulk_order = [a_line(unit_price="10.00", quantity=BULK_DISCOUNT_THRESHOLD)]

    total = invoice_total(bulk_order)

    expected_total = Decimal("114.00")  # 10 x 10.00, less 5% bulk discount, plus 20% VAT
    assert total == expected_total


def test_order_just_above_bulk_threshold_gets_discount():
    bulk_order = [a_line(unit_price="10.00", quantity=BULK_DISCOUNT_THRESHOLD + 1)]

    total = invoice_total(bulk_order)

    expected_total = Decimal("125.40")  # 11 x 10.00, less 5% bulk discount, plus 20% VAT
    assert total == expected_total


def test_order_just_below_bulk_threshold_pays_full_price():
    small_order = [a_line(unit_price="10.00", quantity=BULK_DISCOUNT_THRESHOLD - 1)]

    total = invoice_total(small_order)

    expected_total = Decimal("108.00")  # 9 x 10.00, no discount, plus 20% VAT
    assert total == expected_total


def test_empty_invoice_is_rejected():
    with pytest.raises(ValueError, match="at least one line"):
        invoice_total([])
```

## While reviewing

1. Read [rules.md](rules.md) first and apply every section to every changed unit, production and test. "The author asked for a light review" changes the tone, never the coverage.
2. Check every function against **The first rule: name every step**, every file against **The shape of readable code**, and every test against **Test code**.
3. Report findings most severe first: correctness → design (responsibility, coupling, abstraction, concurrency) → names → duplication → tests → comments and formatting.
4. Each finding: location, the rule broken with its book term or heuristic ID (e.g. *Flag Argument*, CC G31 *Hidden Temporal Coupling*, PSD *Information Leakage*), and the concrete fix.
5. End with a verdict: approve, or request changes.

## Red flags: stop and fix

| Thought | Reality |
|---|---|
| "It's only a demo / quick script." | Demos become production. Same bar. |
| "The author said nothing pedantic." | Tone changes, coverage does not. |
| "It works and is tested." | Working is the minimum, not the goal (PSD *strategic programming*). |
| "That condition is short enough to read inline." | Two clauses get names. |
| "Everyone knows what 0.85 means here." | Name it. |
| "Renaming the flag is enough." | A flag means two functions. |
| "The linter passed, so it's clean." | Linters catch formatting, not design. |
| "It's just test code." | Tests are read more than production code; same bar. |
| "This language does it differently." | Apply the rule with the language's own construct. |
