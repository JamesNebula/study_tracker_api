# test_werkzeug.py
from werkzeug.security import generate_password_hash, check_password_hash

# Test 1: Basic hashing
password = "mypassword123"
hash = generate_password_hash(password)

print("Original password:", password)
print("Generated hash:", hash)
print("Hash length:", len(hash))
print()

# Test 2: Verification
print("Check correct password:", check_password_hash(hash, password))
print("Check wrong password:", check_password_hash(hash, "wrong"))