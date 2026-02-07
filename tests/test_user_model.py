# test_user_model.py
from werkzeug.security import generate_password_hash, check_password_hash

class FakeUser:
    """Minimal test class to isolate password methods."""
    password_hash = None
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        if self.password_hash is None:
            print("⚠️  WARNING: password_hash is None!")
            return None
        return check_password_hash(self.password_hash, password)

# Test the methods
u = FakeUser()
print("Before set_password:")
print("  password_hash =", u.password_hash)

u.set_password("mypassword123")
print("\nAfter set_password:")
print("  password_hash =", u.password_hash[:50] + "..." if u.password_hash else "None")

print("\nPassword checks:")
print("  Correct password:", u.check_password("mypassword123"))
print("  Wrong password:", u.check_password("wrong"))