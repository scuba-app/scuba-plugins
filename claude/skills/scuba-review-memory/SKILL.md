---
name: scuba-review-memory
description: Supplement an existing code review with relevant team decisions, specs, incidents, failed approaches, and established practices from Scuba. Use during PR, branch, or working-tree reviews to catch repeated mistakes and recognize intentional design choices.
license: MIT
---

# Scuba review memory

Bring the team's history into a review that is already happening. Follow the
installed `scuba-memory` skill for connecting, recalling, provenance, and any
filing. If it or Scuba is unavailable, say so briefly and continue the review
without claiming memory coverage.

The existing review owns the repository, diff range, criteria, severity,
verification, and output format. This skill adds evidence to it.

## Recall for the diff

Name the changed behaviors, components, dependencies, and failure modes. Recall
with those names, library-wide, as `scuba-memory` describes. Reuse captures already
read this session. Read the useful ones in full; abstracts are not enough. Keep
each lesson's link, status, scope, and conditions, and check it applies to this
repository and the current code. A personal or unrelated capture is not an
established team practice; say whose note it is instead of presenting it as a
team rule. Keep retrieval proportional to the change.

## Apply it

Turn applicable lessons into checks:

- Prior incidents: does the change reintroduce the failure mechanism?
- Failed approaches: does it repeat the conditions that made them fail?
- Specs and established practices: does it break intended behavior or drop a
  protection the team relies on?
- Intentional trade-offs: does the rationale explain an apparent issue, and do its
  assumptions still hold?

Confirm each candidate in current code: trigger, consequence, location. An analogy
to a past issue is a prompt, not proof. A documented preference is not a defect
unless the review's criteria say so. Historical intent does not excuse a present,
demonstrated failure; suppress a candidate on an old trade-off only after checking
its conditions still hold. When memories conflict, compare scope and status and
state the uncertainty instead of inventing a rule.

## Report

Merge confirmed findings into the existing format, deduplicated, each with the code
location, the consequence, the lesson and why it applies, a source link where the
review audience may see it, and a focused fix. If nothing memory-based remains, say
so briefly when the workflow expects a result. Never disclose a private capture to
a PR audience; report the independent code evidence instead.

This pass does not authorize code changes, posting comments, or writing to Scuba.
If the review settles something durable, use `scuba-memory`'s offer-first filing.
