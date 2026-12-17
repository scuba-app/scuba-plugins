# Project configuration

`.scuba/config.json` at a repository root is optional. It tells agents which
collections the project usually reads first and writes to, and what each holds.
It contains no credentials and grants no access.

```json
{
  "version": 2,
  "collections": [
    {
      "id": "<collection-uuid>",
      "holds": "Engineering decisions, findings, and incidents for this repository",
      "default": true
    },
    {
      "id": "<collection-uuid>",
      "holds": "Product specs and user journeys"
    }
  ]
}
```

- `holds` is one line about what belongs there. It is how an agent chooses where
  a note goes, so write it the way a teammate would describe the collection.
- `default` (at most one) is the fallback for notes that fit no other `holds`.
- Version 1 (`{"version": 1, "engineering_memory": {"collection_id": "..."}}`) is
  still read: treat it as one default collection that holds engineering memory.

Unknown versions, invalid ids, or inaccessible collections are reported, not
guessed around: never write to a different collection in their place. For recall,
a bad config only means you skip the targeted search; library-wide search still
runs.
