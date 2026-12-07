
from rsa_encryption import generate_keys, encrypt_rsa, decrypt_rsa

message = "Hello, this is my RSA encryption project!"

# Generate keys
public_key, private_key = generate_keys()

# Encrypt message
encrypted = encrypt_rsa(message, public_key)

print("Original Message:", message)
print("\nEncrypted Message:", encrypted)

# Decrypt message
decrypted = decrypt_rsa(encrypted, private_key)

print("\nDecrypted Message:", decrypted)
