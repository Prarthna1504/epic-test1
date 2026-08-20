import jwt
import time
import uuid

# ==========================================
# PUT YOUR NEW EPIC CLIENT ID HERE
# ==========================================
CLIENT_ID = "aeb355c0-5067-476b-aacd-5b89c4272840"

# Must match the kid in your jwks.json
KID = "epic-test-key-1"

# Epic token endpoint
AUDIENCE = "https://fhir.epic.com/interconnect-fhir-oauth/oauth2/token"

# ==========================================
# Load private key
# ==========================================
with open("private.pem", "r") as f:
    private_key = f.read()

# Current Unix time
now = int(time.time())

# JWT payload
payload = {
    "iss": CLIENT_ID,
    "sub": CLIENT_ID,
    "aud": AUDIENCE,
    "jti": str(uuid.uuid4()),
    "exp": now + 300,
    "nbf": now,
    "iat": now
}

# JWT header
headers = {
    "alg": "RS384",
    "typ": "JWT",
    "kid": KID
}

# Sign JWT
token = jwt.encode(
    payload,
    private_key,
    algorithm="RS384",
    headers=headers
)

print("\nJWT generated successfully!\n")
print(token)