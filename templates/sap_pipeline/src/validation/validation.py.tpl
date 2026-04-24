import re

def validate_email(email):
    if not isinstance(email, str):
        return "INVALID"

    if email.count("@") != 1:
        return "INVALID_AT"

    pattern = r'^[\\w\\.-]+@[\\w\\.-]+\\.\\w+$'
    if not re.match(pattern, email):
        return "INVALID_FORMAT"

    return "VALID"