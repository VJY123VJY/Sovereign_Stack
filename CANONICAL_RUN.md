# Canonical Run Guide - Sovereign Stack

## Prerequisites
- Python 3.9+
- Dependencies: `pip install fastapi uvicorn PyJWT requests cryptography`

## Startup Sequence
To start the full stack deterministically:

```bash
# 1. Start all services using the orchestrator
python start_all.py
```

This starts:
- **Core** (Port 5503): JWT Authority
- **Flow** (Port 5502): Telemetry Sink
- **Bridge** (Port 5500): Security Enforcer

## Shutdown Sequence
To stop the stack, press `Ctrl+C` in the terminal running `start_all.py`. The orchestrator will send termination signals to all child processes and wait for graceful exit.

## Verification Matrix
To prove end-to-end sovereignty and contract enforcement:

```bash
# Ensure services are running first, then run:
python run_verification.py
```

## Idempotence Proof
The stack is designed to be idempotent. You can stop and restart the stack at any time.
- **Nonces:** `bridge/seen_nonces.json` persists across restarts to prevent replays.
- **Telemetry:** `flow/data/` persists previous events.
- **Artifacts:** `bucket/artifacts/` persists previous decisions.

## Cleaner Restart (Resetting State)
To reset the stack to a clean "zero" state:
```bash
rm bridge/seen_nonces.json
rm -rf flow/data/*
rm -rf bucket/artifacts/*
rm -rf logs/*
```

**Acceptance Status:** FROZEN
**Version:** 1.0.0
