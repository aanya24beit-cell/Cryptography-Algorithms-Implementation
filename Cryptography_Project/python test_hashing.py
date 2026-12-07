
from hashing import generate_hash, verify_hash

message = "Hello World"

# Generate hash
hashed_message = generate_hash(message)

print("Original Message:", message)
print("\nSHA-256 Hash:", hashed_message)

# Verify the message
result = verify_hash(message, hashed_message)

print("\nHash Verification:", result)

# Test with a different message
result2 = verify_hash("Hello Python", hashed_message)

print("Modified Message Verification:", result2)
