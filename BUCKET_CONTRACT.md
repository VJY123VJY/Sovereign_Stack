# Artifact Persistence Contract - Bucket

## Storage Logic
- **Root Directory:** `/bucket/artifacts/`
- **Format:** JSON
- **Immutability:** Once written, artifacts are never modified or deleted.

## Artifact Schema
```json
{
  "metadata": {
    "trace_id": "UUID v4",
    "category": "success | failure",
    "timestamp": "ISO8601 UTC String"
  },
  "data": {
    "status": "allowed | denied",
    "reason": "optional error message",
    "identity": "subject identifier"
  }
}
```

## Naming Convention
`{category}_{trace_id}_{timestamp}.json`

## Supported Categories
1. **success**: Stored when a request is fully validated and allowed.
2. **failure**: Stored for any denial (audit trail of failed attempts).

## Verification Method
Artifacts can be verified by cross-referencing the `trace_id` with `InsightFlow` telemetry logs. A valid execution MUST have matching records in both systems for the same `trace_id`.

**Acceptance Status:** FROZEN
**Version:** 1.0.0
