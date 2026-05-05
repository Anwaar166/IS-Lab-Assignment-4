import hashlib

# ---------- Step 1: RSA Key Generation ----------
p = 5
q = 11

n = p * q
phi = (p - 1) * (q - 1)

e = 3  # public exponent

# Find d (private key)
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

d = mod_inverse(e, phi)

print("Public Key:", (e, n))
print("Private Key:", (d, n))


# ---------- Step 2: Hash Function ----------
def hash_message(message):
    return int(hashlib.sha256(message.encode()).hexdigest(), 16) % n


# ---------- Step 3: Sign Message ----------
def sign(message, d, n):
    msg_hash = hash_message(message)
    signature = pow(msg_hash, d, n)
    return signature


# ---------- Step 4: Verify Signature ----------
def verify(message, signature, e, n):
    msg_hash = hash_message(message)
    decrypted_hash = pow(signature, e, n)

    print("Original Hash:", msg_hash)
    print("Decrypted Hash:", decrypted_hash)

    return msg_hash == decrypted_hash


# ---------- Test ----------
message = "Hello"

print("\nMessage:", message)

signature = sign(message, d, n)
print("Signature:", signature)

result = verify(message, signature, e, n)
print("Verification:", result)


# ---------- Modify Message ----------
tampered_message = "Hella"

print("\nTampered Message:", tampered_message)

result2 = verify(tampered_message, signature, e, n)
print("Verification after tampering:", result2)