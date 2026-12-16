<h1 align="center">clean-code</h1>

<p align="center">
  <em>Your AI writes code that works. This makes it write code that reads.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/github/stars/AymanKastali/clean-code?style=flat-square&color=111111&label=stars" alt="Stars">
  <img src="https://img.shields.io/badge/Claude%20Code-plugin-111111?style=flat-square" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/rules-150%2B-111111?style=flat-square" alt="150+ rules">
  <img src="https://img.shields.io/badge/any-language-111111?style=flat-square" alt="Any language">
  <img src="https://img.shields.io/badge/license-MIT-111111?style=flat-square" alt="MIT license">
</p>

<p align="center">
  <strong>5 classic books &middot; 150+ named rules &middot; any language &middot; tests included &middot; zero config</strong>
</p>

<p align="center">
  <img src="assets/commit-gate.svg" width="820" alt="Claude writes a discount function, the commit gate blocks it on a magic number and an unnamed condition, Claude names them and commits.">
</p>

---

You know the code. It passes the tests. It also takes you twenty minutes to understand one function, `0.85` means something only its author remembers, and `process_order()` does four things, one of them a database write.

AI agents write that code all day. It works, so nobody stops it, and six months later nobody can change it.

**clean-code** puts the reviewer you wish you had inside Claude: the one who has read *Clean Code*, *Refactoring*, *A Philosophy of Software Design*, *The Pragmatic Programmer* and *Code Complete*, and won't let a magic number through, even on a "quick demo".

## 🔍 Before / after

You ask Claude for a discount function.

**❌ Without the plugin.** Correct. You decode every line:

```python
def process_order(user, cart_total, items):
    if user.is_active and not user.is_suspended and (cart_total > 100 or user.tier == "VIP") and len(items) > 0:
        return cart_total * 0.85 if user.tier == "VIP" else cart_total * 0.90
    return None
```

**✅ With the plugin.** Every step has a name, so the function reads as plain English:

```python
def calculate_discounted_total(user: User, items: list[Item]) -> Decimal | None:
    cart_subtotal = sum((item.price for item in items), Decimal("0.00"))
    has_items_in_cart = len(items) > 0
    account_in_good_standing = user.is_active and not user.is_suspended
    is_vip_member = user.tier is Tier.VIP
    is_over_discount_threshold = cart_subtotal > DISCOUNT_THRESHOLD

    is_eligible_for_discount = (
        account_in_good_standing
        and has_items_in_cart
        and (is_over_discount_threshold or is_vip_member)
    )
    if not is_eligible_for_discount:
        return None

    applied_discount = VIP_DISCOUNT_RATE if is_vip_member else STANDARD_DISCOUNT_RATE
    return (cart_subtotal * (1 - applied_discount)).quantize(CENT, rounding=ROUND_HALF_UP)
```

Look at what else changed, beyond the names:

- `cart_total` is gone. It was a second source of truth that could disagree with `items`; now the total is derived.
- Money is `Decimal`, not a float that loses cents.
- `0.85` and `100` are named constants, so the business rule lives in one place.

> [!TIP]
> **The newcomer test:** cover the right-hand side of every line and read only the names. If they tell the whole story, the code is clean.

## 💡 Why it's useful

| Without it | With it |
|---|---|
| Code that works and that you have to decode | Code a newcomer reads top to bottom, once |
| "Just a demo" means anything goes | Same bar for demos, scripts and tests |
| Review happens after the commit, if at all | A fresh-context reviewer on demand, and a gate before every commit Claude makes |
| Generic advice ("keep functions small") | Named rules with book references (*Flag Argument*, CC G31, PSD *Shallow Module*), so every finding is checkable |
| One style forced on every language | Each language keeps its idioms: Go's `err`, Python's `with`, your project's own conventions |

## 🚀 Install

In Claude Code, as two separate prompts:

```
/plugin marketplace add AymanKastali/clean-code
```
```
/plugin install clean-code@clean-code
```

That's it. Keep working as usual: the rules apply on their own.

## 🧰 What you get

| Part | When it runs | What it does |
|---|---|---|
| **`clean-code` skill** | Automatically, whenever Claude writes, changes or reviews code | Applies the rules while the code is written, including on "just make it work" requests. |
| **`/clean-code:review`** | When you type it, optionally with files, a commit range or a branch | Runs the reviewer on your change and shows its report unchanged. |
| **`clean-code:reviewer` agent** | From `/clean-code:review`, or `@agent-clean-code:reviewer` | Reviews with a fresh context, so it judges code it didn't write. Each finding gives `path:line`, the rule broken with its book reference, and the fix, then a verdict. It never edits files. |
| **Commit gate** | Automatically, before Claude runs `git commit` | Checks the staged change and blocks the commit only on clear problems. Claude gets the list, fixes it and commits again. Your own commits are untouched. |

## ⚙️ How it works

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 320}}}%%
flowchart LR
    ask([You ask for code]) --> write[Claude writes it<br/>with the clean-code skill]
    write --> commit{git commit}
    commit --> gate[Commit gate<br/>checks the diff]
    gate -- clean --> done([Committed ✓])
    gate -- blockers --> fix[Claude names the steps]
    fix --> commit
    review[/"/clean-code:review"/] -.-> reviewer["Fresh-context reviewer<br/>path:line · rule · fix"]
```

**The first rule: name every step.** It outranks every other rule. Every intermediate result, every compound condition, every meaningful literal gets a name from the business domain. Guard clauses go first, so the main path runs unindented to the end.

Then the shape of the file: it reads like a newspaper. Purpose first, public functions next, each private helper directly under its first caller.

Then the long tail: [150+ rules in 15 sections](skills/clean-code/rules.md) (names, functions, comments, errors, boundaries, concurrency, tests and more), plus a smell index. Where the books disagree (small functions vs deep modules, comments, error codes), [the skill](skills/clean-code/SKILL.md) says which rule wins.

> [!NOTE]
> **Your rules win.** Precedence, highest first:
>
> 1. Your project's conventions in `CLAUDE.md`, `AGENTS.md` or `CONTEXT.md`
> 2. The language file: [Python](skills/clean-code/languages/python.md), [Go](skills/clean-code/languages/go.md)
> 3. The general rules

## 🛑 What the commit gate blocks

Only what is clear and certain from the diff. Style preferences and naming taste never block a commit.

- **Magic numbers**: `0.85` instead of `VIP_DISCOUNT_RATE`
- **Conditions you have to decode**: three or more clauses inline, or `and` mixed with `or`
- **Flag arguments**: `def price(total, vip): if vip: ...` means it should be two functions
- **Swallowed errors**: `except Exception: return None`
- **Dead code**: commented-out blocks, unused imports, functions and parameters
- **Tests that repeat the formula** they are supposed to check, so they pass when it is wrong
- **Floats for money** instead of an exact decimal type or integer cents

The skill and the reviewer go much further: vague names, train wrecks like `order.customer.address.country`, hidden side effects, shallow modules, shared mutable state, tests that check several behaviours at once.

## 📄 License

[MIT](LICENSE).
