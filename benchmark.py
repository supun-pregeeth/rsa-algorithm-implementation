import os
import time
import pandas as pd
import matplotlib.pyplot as plt
from sympy import randprime, mod_inverse, gcd

# =========================
# Create Output Directories
# =========================

os.makedirs("results", exist_ok=True)
os.makedirs("graphs", exist_ok=True)

RUNS = 20

# =========================
# Standard RSA Benchmark
# =========================

def rsa_test():

    start = time.perf_counter()

    p = randprime(10000, 50000)
    q = randprime(10000, 50000)

    n = p * q

    phi = (p - 1) * (q - 1)

    e = 65537

    if gcd(e, phi) != 1:
        return rsa_test()

    d = mod_inverse(e, phi)

    keygen_time = time.perf_counter() - start

    message = 12345

    start = time.perf_counter()
    cipher = pow(message, e, n)
    encrypt_time = time.perf_counter() - start

    start = time.perf_counter()
    decrypted = pow(cipher, d, n)
    decrypt_time = time.perf_counter() - start

    assert message == decrypted

    return keygen_time, encrypt_time, decrypt_time


# =========================
# Multi-Prime RSA Benchmark
# =========================

def multiprime_test():

    start = time.perf_counter()

    p = randprime(10000, 50000)
    q = randprime(10000, 50000)
    r = randprime(10000, 50000)

    n = p * q * r

    phi = (p - 1) * (q - 1) * (r - 1)

    e = 65537

    if gcd(e, phi) != 1:
        return multiprime_test()

    d = mod_inverse(e, phi)

    keygen_time = time.perf_counter() - start

    message = 12345

    start = time.perf_counter()
    cipher = pow(message, e, n)
    encrypt_time = time.perf_counter() - start

    start = time.perf_counter()
    decrypted = pow(cipher, d, n)
    decrypt_time = time.perf_counter() - start

    assert message == decrypted

    return keygen_time, encrypt_time, decrypt_time


# =========================
# Execute Benchmarks
# =========================

results = []

for i in range(RUNS):

    rsa_k, rsa_e, rsa_d = rsa_test()

    mp_k, mp_e, mp_d = multiprime_test()

    results.append({
        "Run": i + 1,

        "RSA_KeyGen": rsa_k,
        "RSA_Encrypt": rsa_e,
        "RSA_Decrypt": rsa_d,

        "MP_KeyGen": mp_k,
        "MP_Encrypt": mp_e,
        "MP_Decrypt": mp_d
    })

    print(f"Run {i + 1} completed")

# =========================
# Save Detailed Results
# =========================

df = pd.DataFrame(results)

df.to_csv("results/comparison.csv", index=False)

print("\nDetailed benchmark saved:")
print("results/comparison.csv")

# =========================
# Calculate Averages
# =========================

summary = pd.DataFrame({
    "Algorithm": ["RSA", "MultiPrimeRSA"],

    "KeyGen": [
        df["RSA_KeyGen"].mean(),
        df["MP_KeyGen"].mean()
    ],

    "Encrypt": [
        df["RSA_Encrypt"].mean(),
        df["MP_Encrypt"].mean()
    ],

    "Decrypt": [
        df["RSA_Decrypt"].mean(),
        df["MP_Decrypt"].mean()
    ]
})

summary.to_csv("results/summary.csv", index=False)

print("\nAverage Results")
print(summary)

# =========================
# Key Generation Graph
# =========================

ax = summary.plot(
    x="Algorithm",
    y="KeyGen",
    kind="bar",
    legend=False,
    figsize=(8, 5)
)

ax.set_title("Average Key Generation Time")
ax.set_ylabel("Seconds")

plt.tight_layout()
plt.savefig("graphs/keygen_compare.png")
plt.close()

# =========================
# Encryption Graph
# =========================

ax = summary.plot(
    x="Algorithm",
    y="Encrypt",
    kind="bar",
    legend=False,
    figsize=(8, 5)
)

ax.set_title("Average Encryption Time")
ax.set_ylabel("Seconds")

plt.tight_layout()
plt.savefig("graphs/encrypt_compare.png")
plt.close()

# =========================
# Decryption Graph
# =========================

ax = summary.plot(
    x="Algorithm",
    y="Decrypt",
    kind="bar",
    legend=False,
    figsize=(8, 5)
)

ax.set_title("Average Decryption Time")
ax.set_ylabel("Seconds")

plt.tight_layout()
plt.savefig("graphs/decrypt_compare.png")
plt.close()

print("\nGraphs generated successfully!")

print("graphs/keygen_compare.png")
print("graphs/encrypt_compare.png")
print("graphs/decrypt_compare.png")