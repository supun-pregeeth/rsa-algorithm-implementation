from sympy import randprime, mod_inverse, gcd

# Generate three distinct primes
p = randprime(2**341, 2**342)
q = randprime(2**341, 2**342)
r = randprime(2**341, 2**342)

while p == q or p == r or q == r:
    q = randprime(2**341, 2**342)
    r = randprime(2**341, 2**342)

# Multi-prime modulus
n = p * q * r

# Totient
phi = (p - 1) * (q - 1) * (r - 1)

# Public exponent
e = 65537

if gcd(e, phi) != 1:
    raise Exception("e and phi are not coprime")

# Private exponent
d = mod_inverse(e, phi)

print("Public Key:")
print((e, n))

print("\nPrivate Key:")
print((d, n))

# Message
message = 123

if message >= n:
    raise ValueError("Message must be smaller than n")

# Encryption
cipher = pow(message, e, n)

# Decryption
decrypted = pow(cipher, d, n)

print("\nOriginal Message:", message)
print("Encrypted Message:", cipher)
print("Decrypted Message:", decrypted)

if message == decrypted:
    print("\nSUCCESS")
else:
    print("\nFAILED")