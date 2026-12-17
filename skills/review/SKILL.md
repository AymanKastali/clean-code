---
name: review
description: Clean-code review of the current branch, or of the files, commit range or branch given as arguments.
disable-model-invocation: true
---

Run the `clean-code:reviewer` agent on: $ARGUMENTS

If no target is given above, the target is the current branch's change against the default branch (`git diff main...HEAD`, or the repository's default branch in place of `main`) plus uncommitted changes and untracked files; on the default branch itself, the uncommitted changes (`git diff HEAD`, or `git status` in a repository with no commits yet) plus untracked files, or the last commit when there are none.

Pass the agent the target only, not your own opinion of the code, so its review stays independent. Show its report to the user unchanged.
