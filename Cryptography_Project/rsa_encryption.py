
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64


# Generate Public and Private Keys
def generate_keys():

    key = RSA.generate(2048)

    private_key = key.export_key()
    public_key = key.publickey().export_key()

    return public_key, private_key


# RSA Encryption
def encrypt_rsa(message, public_key):

    key = RSA.import_key(public_key)

    cipher = PKCS1_OAEP.new(key)

    encrypted = cipher.encrypt(message.encode("utf-8"))

    return base64.b64encode(encrypted).decode("utf-8")


# RSA Decryption
def decrypt_rsa(encrypted_message, private_key):

    key = RSA.import_key(private_key)

    cipher = PKCS1_OAEP.new(key)

    encrypted = base64.b64decode(encrypted_message)

    decrypted = cipher.decrypt(encrypted)

    return decrypted.decode("utf-8")
