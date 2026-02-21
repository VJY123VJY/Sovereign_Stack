# Telemetry Contract - InsightFlow

## Endpoint Specification
- **URL:** `http://127.0.0.1:5502/ingest`
- **Method:** `POST`
- **Auth:** JWT required in `Authorization: Bearer <token>`
- **Required Scope:** `telemetry:write`

## Event Schema (v1.0.0)
All telemetry events MUST follow this JSON structure:

```json
{
  "timestamp": "ISO8601 UTC String",
  "event_type": "string",
  "source": "string",
  "trace_id": "UUID v4",
  "payload": {
    "key": "value"
  }
}
```

## Canonical Event Types

| Event Type | Source | Description |
|------------|--------|-------------|
| `request.received` | `bridge` | Initial entry of a security request |
| `auth.success` | `bridge` | Successful JWT validation and cryptographic check |
| `auth.failure` | `bridge` | Denied request (expired, tampered, etc) |
| `decision.made` | `bridge` | Final allow/deny decision |
| `degraded.state` | `bridge` | Explicit signaling of internal failure or connectivity loss |

## Persistence Guarantee
- InsightFlow stores events as independent JSON files in `/flow/data/`.
- Filename format: `{trace_id}_{event_type}_{sequence}.json`
- Storage is write-only; events are immutable once accepted.

**Acceptance Status:** FROZEN
**Version:** 1.0.0
