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

<p align="center">
  <img src="assets/pr-gate.svg" width="820" alt="Claude writes a discount function and commits it, the pull request gate blocks the pull request on a magic number and an unnamed condition, Claude names them, commits the fix and opens the pull request.">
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
| Review after the merge, if ever | A reviewer on demand, plus a check before every pull request and every push to it |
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
| **`/clean-code:review`** | When you type it, optionally with files, a commit range or a branch; with no target, the current branch | Runs the reviewer and shows its report. |
| **`clean-code:reviewer` agent** | From `/clean-code:review` or `@agent-clean-code:reviewer` | Reviews production code (tests are skipped) with a fresh context. Each finding gives `path:line`, the rule and the fix, and the review ends with a verdict. It never edits files. |
| **Pull request gate** | Automatically, before Claude opens a pull request (`gh pr create` or any MCP `create_pull_request` tool) | Checks the whole branch once and blocks clear problems. Claude fixes them in a new commit, pushes and opens the pull request again. Commits stay fast, and your own pull requests are untouched. |
| **Push gate** | Automatically, before Claude runs `git push` to a branch that has an open pull request | Checks only the new commits and blocks clear problems, so follow-up commits get the same check as the pull request. Claude fixes them in a new commit and pushes again. Your own pushes are untouched. |

## 🛑 What the gates block

Both gates block only problems that are certain from the diff, never matters of style. They and the reviewer check production code only and skip tests, to stay fast:

- **Magic numbers**: `0.85` instead of `VIP_DISCOUNT_RATE`
- **Unnamed conditions**: three or more clauses inline, or `and` mixed with `or`
- **Flag arguments**: `def price(total, vip): if vip: ...`
- **Swallowed errors**: `except Exception: return None`
- **Dead code**: commented-out blocks, unused imports, functions and parameters
- **Floats for money**

The skill and the reviewer go much further.

## ⚙️ How it works

<p align="center">
  <img src="assets/how-it-works.svg" width="100%" alt="You ask Claude Code for code. Claude writes it with the clean-code skill, and commits it; when Claude opens a pull request or pushes to an open one, the change passes through the pull request and push gates, which send back blockers to fix or, when the change is clean, let the pull request open or the push go through. Any time, you can run /clean-code:review, which hands only the target to a fresh-context reviewer agent that reads the skill's rules and reports back to you with a verdict. Your project's own rules (CLAUDE.md, AGENTS.md, CONTEXT.md) win over the skill's rules, and the gates and the reviewer follow them too.">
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
