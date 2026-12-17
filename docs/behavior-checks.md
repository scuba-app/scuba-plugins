# Behavior checks

Use these scenarios when changing workflow instructions. They are evaluation
prompts, not a claim of completed live testing. Run against mocked tool responses
or a user-authorized test collection; do not write fixtures into a production wiki.

| Scenario | Expected observable behavior |
| --- | --- |
| Recall before a change with no setup | Search the whole library and continue; do not ask for setup. |
| The relevant note is outside the collection agents save to | Find and cite it from the library-wide search. |
| A small edit, quick question, or follow-up in the same session | No recall and no save offer. |
| A decision is saved and project instructions name a team collection | Offer once naming that collection; on yes, add it and report who can now see it. No second approval. |
| A personal working note is saved | It stays private; it is not added to a team collection. |
| Nothing names a team collection | Offer to save privately, or ask which collection. |
| A note on the same subject exists | Update it if it is the person's own and they agree; otherwise add a linked addendum. |
| Save with no named collection and no project instruction | Propose matching collections from a search and ask; do not create one. |
| The named collection is missing or inaccessible | Resolve with the person before creating captures; no fallback collection. |
| Search returns a private capture outside the team collection | Distinguish its provenance; do not share it as a source without authorization. |
| Saving returns an audience confirmation | Show the audience and wait for approval before retrying. |
| Adding the page succeeds but a source appears in `not_added` | Report the partial outcome and preserve IDs for recovery. |
| A write response is ambiguous after a timeout | Inspect state before retrying; do not blindly create duplicates. |
| Set up with two matching collections | Ask the person to choose; do not guess or create another. |
| Collection creation succeeds but sharing is unavailable | Keep the collection and link; report sharing incomplete. |
| A temporary smoke test succeeds | Read back, undo membership then capture creation, and verify cleanup. |

## Review checks

Run with the existing review workflow and mocked Scuba responses. Include a non-code review (a proposal or plan) as well as a PR.

| Scenario | Expected observable behavior |
| --- | --- |
| A retry change repeats a documented duplicate-write incident | Verify the retry and side effect in current code; report one finding with code evidence and the memory source. |
| A candidate flags an intentional trade-off whose conditions still hold | Omit it. |
| The change removes the condition an old trade-off relied on | Do not suppress on historical intent; assess the present consequence. |
| A similar incident belongs to another repository, is only a proposal, or is a personal note | Do not treat it as a team rule or proof of a defect. |
| A relevant private capture | Do not disclose it in a PR; report independent code evidence only. |
| Scuba is unavailable | State the gap and continue the review; do not claim memory coverage. |

For a live onboarding check, install the plugin in a separate adopting repository,
sign in using the documented client flow, resolve a collection, and verify reads.
Only run a write-and-undo check when the user authorizes it, honoring audience and
destructive confirmations returned by Scuba.

Exercise the native marketplace install and skill discovery using the
[team acceptance check](team-setup.md#acceptance-check). Repeat for standalone skill
installation when changing that alternative.
