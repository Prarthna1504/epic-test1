import json
import base64
from cryptography.hazmat.primitives import serialization


def base64url(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("utf-8")


# Load the public key
with open("public.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

# Get RSA public numbers
public_numbers = public_key.public_numbers()

# Convert modulus (n) to bytes
n = public_numbers.n.to_bytes(
    (public_numbers.n.bit_length() + 7) // 8,
    byteorder="big"
)

# Convert exponent (e) to bytes
e = public_numbers.e.to_bytes(
    (public_numbers.e.bit_length() + 7) // 8,
    byteorder="big"
)

# Create JWKS
jwks = {
    "keys": [
        {
            "kty": "RSA",
            "use": "sig",
            "kid": "epic-test-key-1",
            "alg": "RS384",
            "n": base64url(n),
            "e": base64url(e)
        }
    ]
}

# Save JWKS
with open("jwks.json", "w") as f:
    json.dump(jwks, f, indent=2)

print("jwks.json created successfully!")