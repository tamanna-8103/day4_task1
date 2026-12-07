def add(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Only numbers allowed")
    return a + b

def divide(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Only numbers allowed")
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def is_even(n):
    if not isinstance(n, int):
        raise TypeError("Only integer allowed")
    return n % 2 == 0

def validate_email(email):
    if not isinstance(email, str) or not email:
        return False
    if "@" not in email or "." not in email:
        return False
    if email.startswith("@") or email.endswith("@"):
        return False
    return True

def get_grade(marks):
    if not isinstance(marks, (int, float)):
        raise TypeError("Marks must be number")
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be 0-100")
    if marks >= 90:
        return "A"
    if marks >= 75:
        return "B"
    if marks >= 50:
        return "C"
    return "F"