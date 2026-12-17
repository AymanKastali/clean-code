<p align="center">
  <img src=".claude-plugin/icon.png" width="128" alt="clean-code logo: a green check mark between purple curly braces">
</p>

<h1 align="center">clean-code</h1>

<p align="center">
  <em>Your AI writes code that works. This makes it write code that reads.</em>
</p>

<p align="center">
  <a href="https://github.com/AymanKastali/clean-code/stargazers"><img src="https://img.shields.io/github/stars/AymanKastali/clean-code?style=for-the-badge&amp;logoColor=white&amp;labelColor=24292f&amp;logo=github&amp;label=stars&amp;color=8957e5" alt="GitHub stars"></a>
  <a href="https://github.com/AymanKastali/clean-code/releases/latest"><img src="https://img.shields.io/github/v/release/AymanKastali/clean-code?style=for-the-badge&amp;logoColor=white&amp;labelColor=24292f&amp;logo=github&amp;label=release&amp;color=bf8700" alt="Latest release"></a>
  <a href="#-install"><img src="https://img.shields.io/badge/Claude_Code-plugin-D97757?style=for-the-badge&amp;logoColor=white&amp;labelColor=24292f&amp;logo=claude" alt="Claude Code plugin"></a>
  <a href="skills/clean-code/rules.md"><img src="https://img.shields.io/badge/rules-130%2B-2ea043?style=for-the-badge&amp;logoColor=white&amp;labelColor=24292f&amp;logo=bookstack" alt="130+ rules"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-0969da?style=for-the-badge&amp;logoColor=white&amp;labelColor=24292f&amp;logo=opensourceinitiative" alt="MIT license"></a>
</p>

<p align="center">
  <strong>5 classic books &middot; 130+ named rules &middot; production code &middot; zero config</strong>
</p>

---

**AI agents write code that passes the tests, and that nobody can read six months later.**

**clean-code** puts a strict reviewer inside Claude, trained on five classics:

- 📖 *Clean Code*
- 📖 *Refactoring*
- 📖 *A Philosophy of Software Design*
- 📖 *The Pragmatic Programmer*
- 📖 *Code Complete*

It won't let a magic number through, not even in a "quick fix".

## 🔍 Before / after

<p align="center">
  <img src="assets/pr-review.svg" width="100%" alt="A pull request split diff. Left, the old process_order function: one cramped condition with magic numbers, flagged by clean-code-reviewer for magic numbers, an inline and/or condition, money as float, a name that hides its result and a cart_total that can disagree with the items. Right, the clean calculate_discounted_total function where every step has a name.">
</p>

## 💡 Why it's useful

| Without it | With it |
|---|---|
| Code that works, but has to be decoded | Code that reads top to bottom on the first pass |
| Magic numbers, cramped conditions, vague names | Every value, condition and step has a name |
| "Just a quick fix" lowers the bar | Every production change meets the same rules |
| "Looks good to me" reviews | Findings with `path:line`, the rule broken and the fix |
| Advice with no source | Rules named from five books (*Flag Argument*, CC F3) |
| One style forced on every language | Each language keeps its idioms; your project's conventions win |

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
| **`clean-code` skill** | Automatically, whenever Claude writes or reviews production code | Applies the rules as the code is written. |
| **`/clean-code:review`** | When a pull request is ready: `/clean-code:review 42` or the pull request's URL. With no target, it reviews the current branch's open pull request; it also takes files, a commit range or a branch. Add `--fix` to have Claude apply the findings: `/clean-code:review 42 --fix` | Runs the reviewer and shows its report. With `--fix`, Claude then fixes the findings in your working tree, asks when a fix needs your call, and leaves committing to you. |
| **`clean-code:reviewer` agent** | From `/clean-code:review` or `@agent-clean-code:reviewer` | Reviews production code (tests, one-off scripts, demos and examples are skipped) with a fresh context. Each finding gives `path:line`, the rule and the fix, and the review ends with a verdict. It reports and leaves the fixes to you. |

## ⚙️ How it works

<p align="center">
  <img src="assets/how-it-works.svg" width="100%" alt="You ask Claude Code for code, and Claude writes it with the clean-code skill. When a pull request is ready, you run /clean-code:review on it, which hands only the target to a fresh-context reviewer agent that reads the skill's rules and reports back to you with a verdict. Your project's own rules (CLAUDE.md, AGENTS.md, CONTEXT.md) win over the skill's rules, and the reviewer follows them too.">
</p>

**Rule #1 outranks every other: name every step.** Every intermediate result, compound condition and meaningful literal gets a name from the business domain.

Behind it, [the rule catalogue](skills/clean-code/rules.md) covers names, functions, comments, classes, errors, boundaries, concurrency and duplication, each rule traced to its book. Where the books disagree, [the skill](skills/clean-code/SKILL.md) says which one wins.

> [!NOTE]
> **Your rules win.** When two rules conflict, the higher one decides:
>
> 1. Your project's conventions: `CLAUDE.md`, `AGENTS.md`, `CONTEXT.md` or a style guide
> 2. The language's idioms: [Python](skills/clean-code/languages/python.md), [Go](skills/clean-code/languages/go.md), or the standard conventions of any other language
> 3. The general rules

## 📄 License

[MIT](LICENSE).
