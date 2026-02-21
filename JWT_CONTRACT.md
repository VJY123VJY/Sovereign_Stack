# JWT Cryptographic Contract - Sovereign Stack

## Authority
- **Canonical Issuer:** `bhiv-core-authority`
- **Audience:** `bhiv-sovereign-spine`
- **Signing Endpoint:** `http://127.0.0.1:5503/issue`
- **Public Key Endpoint:** `http://127.0.0.1:5503/public-key`

## Cryptographic Parameters
- **Algorithm:** RS256 (RSA Signature with SHA-256)
- **Key Size:** 2048-bit RSA
- **Key Storage:** `/core/keys/` (Protected)

## Token Policy
- **Expiry (exp):** Default T + 3600 seconds (1 hour)
- **Not Before (nbf):** T - 60 seconds (Clock skew allowance)
- **Issued At (iat):** T
- **Nonce (nonce):** Required unique UUID v4 to prevent replay attacks.

## Claims Schema
| Claim | Required | Value / Pattern | Description |
|-------|----------|-----------------|-------------|
| `iss` | Yes | `bhiv-core-authority` | Canonical Issuer |
| `aud` | Yes | `bhiv-sovereign-spine` | Intended Audience |
| `sub` | Yes | String | Subject Identity (e.g. `service:insight-bridge`) |
| `exp` | Yes | NumericDate | Expiration Time |
| `iat` | Yes | NumericDate | Issued At Time |
| `nbf` | Yes | NumericDate | Not Before Time |
| `nonce`| Yes | UUID v4 | Replay protection nonce |
| `scope`| Yes | String | Space-separated permissions |

## Enforcement Rules
1. **Signature Validation:** Bridge MUST validate the RS256 signature against the Core Public Key.
2. **Issuer Check:** `iss` MUST match `bhiv-core-authority` exactly.
3. **Audience Check:** `aud` MUST match `bhiv-sovereign-spine` exactly.
4. **Time Window:** Current time MUST be between `nbf` and `exp`.
5. **Nonce Check:** Bridge MUST track seen nonces and refuse duplicates (Fail-Closed).
6. **Integrity:** Any tampering with the payload or signature MUST result in immediate denial.

**Acceptance Status:** FROZEN
**Version:** 1.0.0
