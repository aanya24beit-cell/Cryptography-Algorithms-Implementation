
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64


# AES Encryption
def encrypt_message(message, key):

    key = key.encode("utf-8")

    if len(key) not in [16, 24, 32]:
        raise ValueError("Key must be 16, 24, or 32 characters long.")

    cipher = AES.new(key, AES.MODE_GCM)

    ciphertext, tag = cipher.encrypt_and_digest(
        message.encode("utf-8")
    )

    encrypted_data = cipher.nonce + tag + ciphertext

    return base64.b64encode(encrypted_data).decode("utf-8")


# AES Decryption
def decrypt_message(encrypted_message, key):

    key = key.encode("utf-8")

    data = base64.b64decode(encrypted_message)

    nonce = data[:16]
    tag = data[16:32]
    ciphertext = data[32:]

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

    decrypted_message = cipher.decrypt_and_verify(
        ciphertext, tag
    )

    return decrypted_message.decode("utf-8")

