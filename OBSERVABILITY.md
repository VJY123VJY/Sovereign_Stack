# Observability Contract - Sovereign Stack

## Log Policy
- **Log Location:** `/logs/bridge_audit.log`
- **Privacy:** NO secrets, NO raw JWTs, NO PII permitted in logs.
- **Traceability:** Every request MUST have a unique `trace_id` (UUID v4) present in all related logs and telemetry.

## Log Format
```
YYYY-MM-DD HH:MM:SS,ms - LEVEL - Event: {event_type} | Trace: {trace_id} | Payload: {payload}
```

## Degraded States (Fail-Closed)
The system is designed to fail-closed. If a dependency is missing, the Bridge MUST refuse the request.

| Failure Scenario | Log Signature | Bridge Response |
|------------------|---------------|-----------------|
| Core Authority Down| `CORE_ISSUER_UNAVAILABLE` | `503 Service Unavailable` |
| Flow Telemetry Down| `TELEMETRY_SINK_UNAVAILABLE` | `Allowed` (Degraded) but logged |
| Nonce DB Corrupt | `NONCE_LOAD_ERROR` | `500 Safety Breach` |
| Signature Mismatch | `auth.failure | reason: signature mismatch` | `401 Unauthorized` |

## Transparency Guarantee
InsightBridge explicitly logs the *reason* for every denial. There are no "silent" failures in the sovereign spine. All security decisions are mirrored to both the local Audit Log and the remote InsightFlow Ingestor.

## Audit Trail
To audit a specific request:
1. Find the `trace_id` in the local `bridge_audit.log`.
2. Cross-reference with the same `trace_id` in `flow/data/`.
3. Verify the final deterministic artifact in `bucket/artifacts/`.

**Acceptance Status:** FROZEN
**Version:** 1.0.0
