import re

# Username: alphanumeric, 5–15 chars
def is_valid_username(username: str) -> bool:
    if not username:
        return False
    if not (5 <= len(username) <= 15):
        return False
    if not username.isalnum():
        return False
    return True


# Password rules:
# 8+ chars, 1 uppercase, 1 lowercase, 1 number, 1 special char
def is_valid_password(password: str) -> bool:
    if not password or len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False

    return True


# Credit card (Luhn algorithm)
def is_valid_credit_card(card_number: str) -> bool:
    if not card_number.isdigit():
        return False

    digits = [int(d) for d in card_number]
    checksum = 0
    reverse_digits = digits[::-1]

    for i, digit in enumerate(reverse_digits):
        if i % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        checksum += digit

    return checksum % 10 == 0


# Phone: (XXX) XXX-XXXX
def is_valid_phone(phone: str) -> bool:
    pattern = r"^\(\d{3}\) \d{3}-\d{4}$"
    return bool(re.match(pattern, phone))
