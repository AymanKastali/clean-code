---
name: clean-code
description: Use when writing, changing, refactoring or reviewing code in any programming language, production code or tests, including quick fixes, demos, scripts and "just make it work" requests, and when someone asks for a light or non-pedantic review.
---

# Clean Code

Code is read far more than it is written. Every line you write or approve must read like well-written prose to a newcomer: intention-revealing names, small focused units, one level of abstraction per function, no duplication, no dead or speculative code.

**Scope:** every programming language, production code and test code when writing; production code only when reviewing. The rules are language-neutral; names in them are illustrations, written in the target language's own casing. Apply each rule with the language's own construct (a record, struct or value class for a value type; the language's exact decimal type, or integer minor units, for money; its standard error mechanism for errors) and follow its standard conventions (CC G24).

**Language file.** Before writing or reviewing a file, read `languages/<language>.md` for its language if one exists ([python.md](languages/python.md), [go.md](languages/go.md)). It holds the worked examples and the idioms that take precedence over a general rule where the two conflict. With no language file, apply the rules through the language's standard conventions.

Precedence, highest first: the project's documented conventions (`CLAUDE.md`, `AGENTS.md`, `CONTEXT.md`, a style guide), then the language file, then these general rules.

**Sources**: *Clean Code* (Martin) **CC**, *Refactoring* 2nd ed. (Fowler) **RF**, *A Philosophy of Software Design* (Ousterhout) **PSD**, *The Pragmatic Programmer* 20th ed. (Hunt & Thomas) **PP**, *Code Complete* 2nd ed. (McConnell) **CCo**. Where the books disagree, the table under **Where the books disagree** decides. The complete rule catalogue is [rules.md](rules.md): the core rules of each book plus every named smell, heuristic and red flag. Read it when reviewing, and whenever a rule below is unclear.

**Violating the letter of these rules is violating their spirit.** Time pressure, "just a demo" and "nothing pedantic" do not lower the bar. Clean code is not slower to write; it is the same code with better names and seams.

## The first rule: name every step

**This rule outranks every other rule here.** A reader understands a function on the first pass, as plain English, without working anything out in their head. To get there, every step the code takes has a name.

1. **Name each intermediate result.** A sum, a count, a lookup or a converted value gets its own variable named for what it means in the domain (`cart_subtotal`, `has_items_in_cart`). It is never nested inside another expression, a condition or a `return`. (CC G19, RF *Extract Variable*)
2. **Name each condition.** A boolean with more than one clause is split into explaining variables, one per business fact (`account_in_good_standing`, `is_vip_member`), then combined under a name that states the decision (`is_eligible_for_discount`). An `if` tests names, never raw expressions: `if is_blank or is_on_no_page:` is fine, but three or more facts, or *and* mixed with *or*, get one name for the decision. A comparison or call counts as a clause. Prefer positive names and conditions (`is_valid`, not `is_not_invalid`). (CC G28, G29; RF *Decompose Conditional*)
3. **Guard clauses first.** Reject the cases you do not handle and return early. The main path then runs at the top level, unindented, to the end of the function. (RF *Replace Nested Conditional with Guard Clauses*, CCo)
4. **Name every literal that carries meaning.** Rates, thresholds, limits, sizes and labels are named constants, or named locals when one function uses them (`vip_discount_rate`, not `0.85`). Bare literals are allowed only for 0, 1, an empty string or collection, and values whose meaning is obvious where they appear. (CC G25)
5. **Each branch of a conditional expression is a name.** `vip_discount_rate if is_vip_member else standard_discount_rate`, never `total * 0.85 if user.tier == "VIP" else total * 0.90`. A branch may be a single call, never arithmetic or a chain. If a branch needs more, use a guard clause.
6. **Typed inputs, one source of truth.** Pass domain value types, not loose primitives. Derive a value from its source instead of also accepting it as a parameter: compute `cart_subtotal` from `items` rather than taking `cart_total` alongside `items`, where the two can disagree. Use exact types for exact values (an exact decimal type or integer minor units for money, never binary floating point). Where type annotations are optional in the language, annotate every function and method, public and private: each parameter and the return type. (RF *Replace Primitive with Object*, *Replace Parameter with Query*; CCo)
7. **Names say what, not how.** `calculate_discounted_total`, not `process_order`; `stock_count`, not `stock`; `item`, not `i`. (CC N1, G20)

The worked before/after example for this rule is under **Name every step** in the language file.

The test: cover the right-hand sides and read only the names, top to bottom. If that tells the whole story of the function, the function passes.

Do not overdo it. A name that only repeats its expression (`items_length = len(items)`) adds nothing. Name the *meaning* (`has_items_in_cart`), and keep functions small and deep, as below.

## Where the books disagree

| Topic | Rule here |
|---|---|
| Function size | Small and focused (CC), but never *shallow* (PSD): a function earns its existence by hiding real work behind a simpler interface. Split by responsibility, never by line count, and never into one-line pass-throughs. |
| Comments | Code says *what*; comments say *why* and record what the code cannot (units, invariants, a non-obvious reason, an interface contract). A comment that restates the code is deleted. (CC ch. 4, PSD ch. 12–13) |
| Classes | Prefer deep modules with small interfaces (PSD) over many tiny classes; split a class when it has more than one reason to change (CC SRP), not to make it shorter. |
| Errors | Use the language's error mechanism rather than error codes (CC), and first try to define the error out of existence with an API that cannot be misused (PSD). |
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

The worked before/after example is under **Line shape** in the language file.

## While writing: the smells agents miss

Check each before you hand code over:

1. **Names.** No `Manager`, `Helper`, `Processor`, `Util`, `Data`, `Info`, `handle`, `process`, `do`, `res`, `tmp`, no one-letter names outside tiny loops. A name says what the thing *is* or *does* in the domain, and names every side effect (`get_or_create_session`, not `get_session`). (CC N1–N7)
2. **One meaning per name and constant.** Never reuse a constant or variable for a different idea because the value matches. (CC, CCo)
3. **Flag arguments.** A boolean that switches behaviour means two functions. Split them. (CC F3, G15)
4. **Command–query separation.** A function either changes state or returns information, not both. (CC, RF *Separate Query from Modifier*)
5. **Law of Demeter.** No train wrecks (`order.customer.address.country`, `a.b().c().d`). Ask the nearest object. (CC G36, RF *Message Chains*)
6. **One responsibility per unit.** Calculation, I/O and side effects live in separate units; the orchestrating function only wires them. Collaborators with side effects (database, network, clock, randomness) are passed in, not created inside or reached through globals, so construction is separate from use. (CC ch. 10–11, PSD)
7. **One level of abstraction per function.** Policy ("apply VAT") and mechanics (string slicing, dictionary lookups) live in different functions. (CC G6, G34)
8. **Errors.** No catch-all handler that swallows an error or returns null or a default; no null where a collection is expected; handle the narrowest error you can, and say what failed with which input. Release every resource you acquire, on every path. (CC ch. 7, PP *Finish What You Start*)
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

The worked before/after example is under **Test code** in the language file.

## While reviewing

1. Read [rules.md](rules.md) first and apply every section to every changed unit of production code; reviews skip test code. "The author asked for a light review" changes the tone, never the coverage.
2. Check every function against **The first rule: name every step** and every file against **The shape of readable code**.
3. Report findings most severe first: correctness → design (responsibility, coupling, abstraction, concurrency) → names → duplication → comments and formatting.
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
| "This language does it differently." | Apply the rule with the language's own construct; the language file says where its idiom wins. |
