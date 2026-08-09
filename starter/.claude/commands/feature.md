---
description: Full pipeline for a new feature — plan, approve, build, review, test
---

Build the feature described in: $ARGUMENTS

Follow this pipeline exactly and do not skip stages:

1. Read docs/spec.md and the relevant feature file in docs/features/.
2. Delegate to the roblox-architect subagent to produce a technical plan.
3. Present the plan to me as a numbered summary with any ambiguities flagged.
   STOP HERE and wait for my explicit approval. Do not write code.
4. On approval, delegate to luau-implementer to build it step by step.
5. Delegate to code-reviewer for a hostile review of the full diff.
6. Fix every BLOCKER and HIGH finding. List MEDIUM/NIT findings for me to decide
   on — do not silently fix or silently ignore them.
7. Delegate to playtest-qa to verify against the acceptance criteria.
8. Commit, then write the session report.
