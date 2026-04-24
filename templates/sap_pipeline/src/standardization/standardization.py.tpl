def standardize_email(email):
    if not isinstance(email, str):
        return email
    return email.strip().lower().replace(" ", "")