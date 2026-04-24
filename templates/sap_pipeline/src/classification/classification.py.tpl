def classify(status):
    if status == "VALID":
        return "AUTO_FIX"
    elif "INVALID" in status:
        return "INVALID"
    return "REVIEW"