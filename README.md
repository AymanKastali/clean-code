# clean-code

A Claude Code plugin that makes Claude write, change and review code by the rules of five textbooks:

- *Clean Code*, Robert C. Martin
- *Refactoring* (2nd ed.), Martin Fowler
- *A Philosophy of Software Design*, John Ousterhout
- *The Pragmatic Programmer* (20th ed.), David Thomas and Andrew Hunt
- *Code Complete* (2nd ed.), Steve McConnell

It works for any programming language, covers production code and tests, and gives its examples in Python.

## Install

In Claude Code:

```
/plugin marketplace add AymanKastali/clean-code
/plugin install clean-code@clean-code
```

## What you get

| Part | How it runs | What it does |
|---|---|---|
| `clean-code` skill | Automatically, whenever Claude writes, changes or reviews code | Applies the rules while the code is written. The core rules are in [SKILL.md](skills/clean-code/SKILL.md), and the full catalogue (the core rules of each book plus every named smell, heuristic and red flag) is in [rules.md](skills/clean-code/rules.md). |
| `/clean-code:review` | When you type it, optionally followed by files, a commit range or a branch | Reviews the current changes with the reviewer agent and shows its findings. |
| `clean-code:reviewer` agent | From `/clean-code:review`, or `@agent-clean-code:reviewer` | Reviews with a fresh context, so it judges code it did not write. Reports each finding with its location, the rule broken and the fix, then gives a verdict. It never edits files. |

Your project's own conventions (`CLAUDE.md`, `AGENTS.md`, `CONTEXT.md`) win over the general rules.

## Other agents

`skills/clean-code/` follows the open Agent Skills format (`SKILL.md` plus a supporting file), so any agent that reads skills can use that folder as it is.

## License

MIT
