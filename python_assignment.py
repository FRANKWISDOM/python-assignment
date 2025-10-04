users = {}

def register(email: str, name: str, password: str) -> dict:
    """
    Register a new user with validation.
    Returns success dict with user_id or error dict.
    """
    if '@' not in email:
        return {"status": "error", "message": "Invalid email"}
    if len(password) < 8 or not any(c.isdigit() for c in password):
        return {"status": "error", "message": "Weak password"}
    for u in users.values():
        if u["email"] == email:
            return {"status": "error", "message": "User email already taken"}
    user_id = max(users.keys()) + 1 if users else 1
    users[user_id] = {
        "email": email,
        "name": name,
        "password": password,  # Plaintext for now; hash in production
        "is_admin": False
    }
    return {"status": "success", "message": "User registered successfully", "user_id": user_id}

def login(email: str, password: str) -> dict:
    """
    Login user by email and password.
    Returns success dict with user_id or error dict.
    """
    for uid, u in users.items():
        if u["email"] == email and u["password"] == password:
            return {"status": "success", "message": "Login successful", "user_id": uid}
    return {"status": "error", "message": "Invalid email or password"}

def remove_user(user_id: int) -> dict:
    """
    Remove user by ID.
    Returns success or error dict.
    """
    if user_id in users:
        del users[user_id]
        return {"status": "success", "message": "User removed successfully"}
    return {"status": "error", "message": "User not found"}

# Bonus Functions

def list_users() -> list:
    """
    List all users (ID, email, name only - no passwords).
    Returns list of dicts.
    """
    return [{"id": uid, "email": u["email"], "name": u["name"]} for uid, u in users.items()]

def update_password(user_id: int, old_password: str, new_password: str) -> dict:
    """
    Update password after validating old one and new password strength.
    Returns success or error dict.
    """
    if user_id not in users:
        return {"status": "error", "message": "User not found"}
    u = users[user_id]
    if u["password"] != old_password:
        return {"status": "error", "message": "Invalid old password"}
    if len(new_password) < 8 or not any(c.isdigit() for c in new_password):
        return {"status": "error", "message": "Weak new password"}
    u["password"] = new_password
    return {"status": "success", "message": "Password updated successfully"}

# Example Usage (Run this to test)
if __name__ == "__main__":
    # Register
    print(register("test@example.com", "John Doe", "password123"))
    
    # Login
    print(login("test@example.com", "password123"))
    
    # List users
    print(list_users())
    
    # Update password
    print(update_password(1, "password123", "newpass456"))
    
    # Remove user
    print(remove_user(1))
    
    # Error cases
    print(register("invalid-email", "Jane Doe", "weakpass"))
    print(register("test@example.com", "Duplicate", "password123"))  # Should error if not removed
    print(login("nonexistent@example.com", "wrongpass"))
    
    print("Final users:", users)