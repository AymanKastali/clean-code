---
name: review
description: Clean-code review of the current changes, or of the files, commit range or branch given as arguments.
disable-model-invocation: true
---

Run the `clean-code:reviewer` agent on: $ARGUMENTS

If no target is given above, the target is the uncommitted changes (`git diff HEAD`, or `git status` in a repository with no commits yet, plus untracked files), or the last commit when there are none.

Pass the agent the target only, not your own opinion of the code, so its review stays independent. Show its report to the user unchanged.
