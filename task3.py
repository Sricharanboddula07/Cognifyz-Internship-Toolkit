import string

def check_password_strength(password):
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_special = any(ch in string.punctuation for ch in password)
    long_enough = len(password) >= 8

    # evaluate strength
    score = sum([has_upper, has_lower, has_digit, has_special, long_enough])

    if score == 5:
        return "Strong Password ✅"
    elif score >= 3:
        return "Moderate Password ⚠️"
    else:
        return "Weak Password ❌"

# Example usage
print(check_password_strength("Password123!"))  # Strong
print(check_password_strength("pass12"))       # Weak
print(check_password_strength("Hello123"))     # Moderate
