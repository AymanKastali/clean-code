---
name: review
description: Clean-code review of a pull request (number or URL), or of the files, commit range or branch given as arguments; with none, the current branch's open pull request. Add --fix to apply the findings after the report.
argument-hint: "[pull request | files | commit range | branch] [--fix]"
disable-model-invocation: true
---

Arguments: $ARGUMENTS

`--fix` is a flag, not part of the target: take it out of the arguments, and what remains is the target.

Run the `clean-code:reviewer` agent on the target. If there is no target, pass none; the agent uses its default target, the current branch's open pull request, else the current branch.

Pass the agent the target only, not your own opinion of the code, so its review stays independent. Show its report to the user unchanged.

Without `--fix`, stop here.

With `--fix` and a verdict of `approve`, stop here too. With `--fix` and a verdict of `request changes`, fix the findings yourself, following the `clean-code` skill:

1. Edit the reviewed code in the working tree. When the target is a pull request or branch that is not checked out, check it out first (`gh pr checkout <pull request>`, `git switch <branch>`); if the working tree has uncommitted changes, stop and ask the user instead.
2. Fix every finding. When a fix depends on something only the user knows, such as what a name means in the business or which behaviour is intended, ask before guessing. If you cannot ask, leave that finding unfixed and list the question.
3. Run the project's tests, if it has any, and fix what your changes broke.
4. Do not commit or push. Say which branch you checked out, if you switched; list what you changed, and each finding you did not fix with the reason.
