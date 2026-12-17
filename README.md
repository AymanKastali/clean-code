<p align="center">
  <img src=".claude-plugin/icon.png" width="128" alt="clean-code logo: a green check mark between purple curly braces">
</p>

<h1 align="center">clean-code</h1>

<p align="center">
  <em>Your AI writes code that works. This makes it write code that reads.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/github/stars/AymanKastali/clean-code?style=flat-square&color=111111&label=stars" alt="Stars">
  <img src="https://img.shields.io/badge/Claude%20Code-plugin-111111?style=flat-square" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/rules-150%2B-111111?style=flat-square" alt="150+ rules">
  <img src="https://img.shields.io/badge/license-MIT-111111?style=flat-square" alt="MIT license">
</p>

<p align="center">
  <strong>5 classic books &middot; 150+ named rules &middot; tests included &middot; zero config</strong>
</p>

---

AI agents write code that passes the tests and that nobody can read six months later. **clean-code** puts a strict reviewer inside Claude, trained on *Clean Code*, *Refactoring*, *A Philosophy of Software Design*, *The Pragmatic Programmer* and *Code Complete*. It won't let a magic number through, not even in a "quick demo".

## 🔍 Before / after

**❌ Without the plugin.** It works, but you have to decode it:

```python
def process_order(user, cart_total, items):
    if user.is_active and not user.is_suspended and (cart_total > 100 or user.tier == "VIP") and len(items) > 0:
        return cart_total * 0.85 if user.tier == "VIP" else cart_total * 0.90
    return None
```

**✅ With the plugin.** Every step has a name, so it reads like plain English:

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

Also: the total is computed from `items` instead of passed in, money is `Decimal`, and `0.85` and `100` are now named constants.

> [!TIP]
> **The newcomer test:** read only the names on the left. If they tell the whole story, the code is clean.

## 💡 Why it's useful

| Without it | With it |
|---|---|
| Code you have to decode | Code a newcomer reads once, top to bottom |
| "Just a demo" means anything goes | Demos, scripts and tests meet the same bar |
| Review after the merge, if ever | A reviewer you run when a pull request is ready |
| Vague advice | Named rules with book references (*Flag Argument*, CC G31) |
| One style for every language | Each language keeps its idioms, and your conventions win |

## 🚀 Install

In Claude Code, run these as two separate prompts:

```
/plugin marketplace add AymanKastali/clean-code
```
```
/plugin install clean-code@clean-code
```

That's it. The rules apply on their own.

## 🧰 What you get

| Part | When it runs | What it does |
|---|---|---|
| **`clean-code` skill** | Automatically, whenever Claude writes or reviews code | Applies the rules as the code is written. |
| **`/clean-code:review`** | When a pull request is ready: `/clean-code:review 42` or the pull request's URL. With no target, it reviews the current branch's open pull request; it also takes files, a commit range or a branch | Runs the reviewer and shows its report. |
| **`clean-code:reviewer` agent** | From `/clean-code:review` or `@agent-clean-code:reviewer` | Reviews production code (tests are skipped) with a fresh context. Each finding gives `path:line`, the rule and the fix, and the review ends with a verdict. It never edits files. |

## ⚙️ How it works

<p align="center">
  <img src="assets/how-it-works.svg" width="100%" alt="You ask Claude Code for code, and Claude writes it with the clean-code skill. When a pull request is ready, you run /clean-code:review on it, which hands only the target to a fresh-context reviewer agent that reads the skill\'s rules and reports back to you with a verdict. Your project\'s own rules (CLAUDE.md, AGENTS.md, CONTEXT.md) win over the skill\'s rules, and the reviewer follows them too.">
</p>

**Rule #1: name every step.** Every intermediate result, compound condition and meaningful literal gets a name from the business domain. After that come [150+ rules in 15 sections](skills/clean-code/rules.md). Where the books disagree, [the skill](skills/clean-code/SKILL.md) says which rule wins.

> [!NOTE]
> **Your rules win.** Precedence, highest first:
>
> 1. Your project's conventions in `CLAUDE.md`, `AGENTS.md` or `CONTEXT.md`
> 2. The language file: [Python](skills/clean-code/languages/python.md), [Go](skills/clean-code/languages/go.md)
> 3. The general rules

## 📄 License

[MIT](LICENSE).
