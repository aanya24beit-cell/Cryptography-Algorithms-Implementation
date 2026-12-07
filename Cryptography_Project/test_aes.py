
from aes_encryption import encrypt_message, decrypt_message

message = "Hello, this is my first cryptography project!"

key = "1234567890123456"

encrypted = encrypt_message(message, key)

print("Original Message:", message)
print("Encrypted Message:", encrypted)

decrypted = decrypt_message(encrypted, key)

print("Decrypted Message:", decrypted)
