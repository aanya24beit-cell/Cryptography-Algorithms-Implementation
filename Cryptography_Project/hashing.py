
import hashlib


# SHA-256 Hash Generation
def generate_hash(message):

    result = hashlib.sha256(
        message.encode("utf-8")
    ).hexdigest()

    return result


# Verify Message Using Hash
def verify_hash(message, original_hash):

    new_hash = generate_hash(message)

    return new_hash == original_hash
