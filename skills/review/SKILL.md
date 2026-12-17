---
name: review
description: Clean-code review of the current branch, or of the files, commit range or branch given as arguments.
disable-model-invocation: true
---

Run the `clean-code:reviewer` agent on: $ARGUMENTS

If no target is given above, pass none; the agent uses its default target, the current branch.

Pass the agent the target only, not your own opinion of the code, so its review stays independent. Show its report to the user unchanged.
