# Page template

A page must make sense to a reader with no other context (the goldfish check).
Keep the how in the work itself and link to it. Use only the sections that carry
information, and write so the page is found by searching the subject's everyday
names.

```markdown
# <Kind>: <specific subject>

> <kind> · area: <project, product area, customer, or team> · <date> · status: <status> · author: <author>

## Problem
What we are trying to accomplish and for whom, in a few plain sentences.

## What good looks like
The intended result and how we will judge it (acceptance criteria). For a product,
the behavior people should see.

## Approach
The chosen approach in plain prose. No step-by-step plan; that belongs with the work.

## Alternatives rejected
What we considered and why we said no. These keep future sessions from re-arguing
settled questions.

## Outcome
What actually happened, with evidence and its limits. Update it when things change.

## Where it lives
- <doc, deck, record, dashboard, or repo> — why it matters

## Sources
- <discussion, ticket, PR, or capture link>
```

Kinds: `Brief`, `Decision`, `Finding`, `Incident`, `Runbook`. Statuses: `proposed`,
`approved`, `in-progress`, `done`, `abandoned`, `superseded`. Verify an outcome before
choosing its status. Attribute only to people you know wrote or decided it.
