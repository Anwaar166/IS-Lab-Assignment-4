# ---------- Step 1: Choose small primes ----------
p = 17
q = 11

n = p * q
phi = (p - 1) * (q - 1)

# ---------- Step 2: Choose e ----------
e = 3  # must be coprime with phi

# ---------- Step 3: Find d ----------
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (d * e) % phi == 1:
            return d

d = mod_inverse(e, phi)

print("Public Key (e, n):", (e, n))
print("Private Key (d, n):", (d, n))


# ---------- Step 4: Encryption ----------
def encrypt(message, e, n):
    encrypted = []
    for char in message:
        m = ord(char)  # convert char to number
        c = (m ** e) % n
        encrypted.append(c)
    return encrypted


# ---------- Step 5: Decryption ----------
def decrypt(cipher, d, n):
    decrypted = ""
    for c in cipher:
        m = (c ** d) % n
        decrypted += chr(m)
    return decrypted


# ---------- Test ----------
message = "Hi"

print("\nOriginal Message:", message)

cipher = encrypt(message, e, n)
print("Encrypted:", cipher)

decrypted = decrypt(cipher, d, n)
print("Decrypted:", decrypted)