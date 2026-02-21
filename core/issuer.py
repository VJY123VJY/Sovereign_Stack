from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import jwt
import datetime
import uuid
import os

app = FastAPI(title="Sovereign Core - JWT Authority")

# Load keys
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIVATE_KEY_PATH = os.path.join(BASE_DIR, "core", "keys", "private.pem")
PUBLIC_KEY_PATH = os.path.join(BASE_DIR, "core", "keys", "public.pem")

try:
    with open(PRIVATE_KEY_PATH, "r") as f:
        PRIVATE_KEY = f.read()

    with open(PUBLIC_KEY_PATH, "r") as f:
        PUBLIC_KEY = f.read()
except FileNotFoundError:
    print(f"CRITICAL: Keys not found at {PRIVATE_KEY_PATH}. Run key generation first.")
    exit(1)

ISSUER = "bhiv-core-authority"
AUDIENCE = "bhiv-sovereign-spine"

class TokenRequest(BaseModel):
    sub: str
    scope: str
    expiry_seconds: int = 3600

@app.get("/health")
async def health():
    return {"status": "healthy", "service": "core-authority"}

@app.get("/public-key")
async def get_public_key():
    return {"public_key": PUBLIC_KEY}

@app.post("/issue")
async def issue_token(req: TokenRequest):
    utc_now = datetime.datetime.now(datetime.timezone.utc)
    payload = {
        "iss": ISSUER,
        "aud": AUDIENCE,
        "sub": req.sub,
        "iat": utc_now,
        "nbf": utc_now - datetime.timedelta(seconds=60),
        "exp": utc_now + datetime.timedelta(seconds=req.expiry_seconds),
        "nonce": str(uuid.uuid4()),
        "scope": req.scope
    }
    try:
        token = jwt.encode(payload, PRIVATE_KEY, algorithm="RS256")
        return {"access_token": token, "token_type": "bearer"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Token generation failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=5503)
