import requests
import time
import jwt
import uuid
import os
import json
import subprocess
import signal

BASE_URL_CORE = "http://127.0.0.1:5503"
BASE_URL_FLOW = "http://127.0.0.1:5502"
BASE_URL_BRIDGE = "http://127.0.0.1:5500"

VERIFICATION_DIR = "verification"
os.makedirs(VERIFICATION_DIR, exist_ok=True)

def log_result(scenario, details):
    filepath = os.path.join(VERIFICATION_DIR, f"{scenario}.json")
    with open(filepath, "w") as f:
        json.dump(details, f, indent=2)
    print(f"Captured: {scenario}")

def get_token(sub="service:test", scope="telemetry:write", expiry=3600):
    resp = requests.post(f"{BASE_URL_CORE}/issue", json={
        "sub": sub,
        "scope": scope,
        "expiry_seconds": expiry
    })
    return resp.json()["access_token"]

def run_test(name, token, expected_status=200):
    try:
        start_time = time.time()
        resp = requests.post(f"{BASE_URL_BRIDGE}/enforce", 
                             headers={"Authorization": f"Bearer {token}"},
                             timeout=5)
        duration = time.time() - start_time
        
        result = {
            "scenario": name,
            "status_code": resp.status_code,
            "response": resp.json() if resp.status_code != 500 else "Internal Error",
            "duration": duration,
            "success": resp.status_code == expected_status
        }
        return result
    except Exception as e:
        return {"scenario": name, "error": str(e), "success": False}

def main():
    print("Starting Sovereign Stack Verification Matrix...")
    
    # 1. Valid Request
    print("Scenario 1: Valid Request")
    token = get_token()
    res1 = run_test("1_valid_request", token, 200)
    log_result("1_valid_request", res1)

    # 2. Expired JWT
    print("Scenario 2: Expired JWT")
    expired_token = get_token(expiry=-10) # 10 seconds ago
    res2 = run_test("2_expired_jwt", expired_token, 401)
    log_result("2_expired_jwt", res2)

    # 3. Tampered JWT
    print("Scenario 3: Tampered JWT")
    valid_token = get_token()
    parts = valid_token.split(".")
    # Tamper with the payload (middle part)
    tampered_token = f"{parts[0]}.eyJoZWxsbyI6ICJ3b3JsZCJ9.{parts[2]}" 
    res3 = run_test("3_tampered_jwt", tampered_token, 401)
    log_result("3_tampered_jwt", res3)

    # 4. Replay Attempt
    print("Scenario 4: Replay Attempt")
    token_replay = get_token()
    run_test("non_logged_replay_first", token_replay, 200)
    res4 = run_test("4_replay_attempt", token_replay, 401)
    log_result("4_replay_attempt", res4)

    # 5. Rate Limit Breach
    print("Scenario 5: Rate Limit Breach")
    # For rate limit, we need different tokens (different nonces) for the same 'sub'
    sub_id = "rate-limited-user"
    for i in range(5):
        t = get_token(sub=sub_id)
        requests.post(f"{BASE_URL_BRIDGE}/enforce", headers={"Authorization": f"Bearer {t}"})
    
    # The 6th attempt should trigger the rate limit
    final_token = get_token(sub=sub_id)
    res5 = run_test("5_rate_limit_breach", final_token, 401)
    log_result("5_rate_limit_breach", res5)

    # Note: Scenario 6 and 7 require stopping services, which we'll do manually or in a separate step if needed.
    # For now, let's just run these 5.

    print("\nVerification Matrix Complete. Check /verification/ for artifacts.")

if __name__ == "__main__":
    main()
