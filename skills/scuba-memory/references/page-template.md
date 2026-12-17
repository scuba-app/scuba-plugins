# Page template

A page must make sense to a reader with no other context (the goldfish check).
Keep the how in the artifact; point to it instead. Use only the sections that
carry information, and write so the page is found by searching the area's
everyday names.

```markdown
# <Kind>: <specific subject>

> <kind> · area: <feature, product area, account, or system> · <date> · status: <status> · author: <author>

## Problem
What we are trying to accomplish and for whom, in 3–5 plain sentences.

## Intended behavior
How it should work from the user's or customer's side: journeys, rules, edge cases.

## Approach
The big pieces and how they fit, in plain prose. No file-by-file plan; that belongs
in the PR or task, not memory.

## Alternatives rejected
What we considered and why we said no. These keep future sessions from re-arguing
settled questions.

## Acceptance criteria
How we will know it worked.

## Outcome
What actually happened, with evidence and its limits. Update when it ships or changes.

## Where it lives
- <file, doc, dashboard, or record> — why it matters

## Sources
- <PR, discussion, ticket, or capture link>
```

Kinds: `Spec`, `Decision`, `Finding`, `Incident`, `Runbook`. Statuses: `proposed`,
`approved`, `in-review`, `landed`, `abandoned`, `superseded`. Verify an outcome before
choosing its status. Attribute only to people you know wrote or decided it.
