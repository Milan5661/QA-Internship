import re

def is_valid_username(username):
    """Check if username is alphanumeric and 5-15 characters long."""
    return bool(re.match(r'^[a-zA-Z0-9]{5,15}$', str(username)))

def is_valid_password(password):
    
    if len(str(password)) < 8:
        return False
    if not re.search(r'[A-Z]', str(password)):
        return False
    if not re.search(r'[a-z]', str(password)):
        return False
    if not re.search(r'[0-9]', str(password)):
        return False
    if not re.search(r'[^A-Za-z0-9]', str(password)):
        return False
    return True

def is_valid_credit_card(number):
    
    number = ''.join(filter(str.isdigit, str(number)))
    
    if len(number) == 16:
        if number[0] == '4': 
            return True
        if 51 <= int(number[:2]) <= 55: 
            return True
        if 2221 <= int(number[:4]) <= 2720:  
            return True
    return False

def is_valid_phone(phone):
    pattern = r'^\D*(\d\D*){10}$'
    return bool(re.match(pattern, str(phone)))
