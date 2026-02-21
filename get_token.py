import requests
import sys

BASE_URL_CORE = "http://127.0.0.1:5500"

def get_token(sub="admin:manual-test", scope="telemetry:write", expiry=3600):
    try:
        resp = requests.post(f"{BASE_URL_CORE}/issue", json={
            "sub": sub,
            "scope": scope,
            "expiry_seconds": expiry
        })

        resp.raise_for_status()

        token = resp.json()["access_token"]

        print("\n--- SOVEREIGN ACCESS TOKEN ---")
        print(token)
        print("-------------------------------\n")

        print("To use in Swagger:")
        print("1. Click Authorize")
        print("2. Paste token")
        print("3. Click Execute")

    except Exception as e:
        print(f"FAILED TO GET TOKEN: {e}")

if __name__ == "__main__":
    get_token()