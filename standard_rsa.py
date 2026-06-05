from sympy import randprime, mod_inverse, gcd


def generate_keys(bits=1024):
    """
    Generate RSA public and private keys.
    """

    # Generate two primes of half the key size
    p = randprime(2 ** (bits // 2 - 1), 2 ** (bits // 2))
    q = randprime(2 ** (bits // 2 - 1), 2 ** (bits // 2))

    while p == q:
        q = randprime(2 ** (bits // 2 - 1), 2 ** (bits // 2))

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537

    # Ensure e and phi are coprime
    if gcd(e, phi) != 1:
        raise Exception("e and phi are not coprime")

    d = mod_inverse(e, phi)

    public_key = (e, n)
    private_key = (d, n)

    return public_key, private_key


def encrypt(message, public_key):
    """
    Encrypt an integer message.
    """
    e, n = public_key

    if message >= n:
        raise ValueError("Message must be smaller than n")

    return pow(message, e, n)


def decrypt(ciphertext, private_key):
    """
    Decrypt ciphertext.
    """
    d, n = private_key

    return pow(ciphertext, d, n)


def main():
    # Generate keys
    public_key, private_key = generate_keys(1024)

    print("Public Key:")
    print(public_key)

    print("\nPrivate Key:")
    print(private_key)

    # Example message
    message = 123

    print("\nOriginal Message:", message)

    # Encrypt
    cipher = encrypt(message, public_key)
    print("Encrypted Message:", cipher)

    # Decrypt
    recovered = decrypt(cipher, private_key)
    print("Decrypted Message:", recovered)

    if recovered == message:
        print("\nRSA Test PASSED")
    else:
        print("\nRSA Test FAILED")


if __name__ == "__main__":
    main()