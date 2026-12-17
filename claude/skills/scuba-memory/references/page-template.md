# Page template

Use only the sections that carry information. A short page beats a filled-in form.
Write so the page is found by searching the area's everyday names.

```markdown
# <Kind>: <specific subject>

> <kind> · area: <feature, product area, account, or system> · <date> · status: <status> · author: <author>

## Context
What required a choice or prompted the investigation, and the constraints that mattered.

## What we decided / what is true
The decision, the intended behavior, or the finding, with its scope.

## Why, and what we rejected
The reasoning, the alternatives, and what was actually tried.

## Evidence
Observed results and the limits of the conclusion.

## Where it lives
- <file, doc, dashboard, or record> @ <revision or date> — why it matters

## Sources
- <PR, discussion, ticket, or capture link>
```

Kinds: `Decision`, `Spec` (how something should behave), `Journey` (a user or
customer path), `Finding`, `Incident`, `Runbook`. Statuses: `proposed`,
`in-review`, `accepted`, `landed`, `abandoned`, `superseded`. Verify an outcome
before choosing its status.

"Where it lives" anchors describe one revision; check them before reuse. Keep the
how out of the page: point to the artifact that holds it.
