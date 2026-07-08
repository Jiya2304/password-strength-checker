import re


def check_password(password):
    score = 0
    feedback = []

    length = len(password) >= 8
    upper = bool(re.search(r"[A-Z]", password))
    lower = bool(re.search(r"[a-z]", password))
    digit = bool(re.search(r"\d", password))
    special = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))

    if length:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if upper:
        score += 1
    else:
        feedback.append("Add an uppercase letter.")

    if lower:
        score += 1
    else:
        feedback.append("Add a lowercase letter.")

    if digit:
        score += 1
    else:
        feedback.append("Add a number.")

    if special:
        score += 1
    else:
        feedback.append("Add a special character.")

    return {
        "score": score,
        "feedback": feedback,
        "length": length,
        "upper": upper,
        "lower": lower,
        "digit": digit,
        "special": special,
    }