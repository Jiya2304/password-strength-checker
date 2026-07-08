import random
import string

def generate_password(length=14):
    characters = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        "!@#$%^&*()"
    )

    return "".join(random.choice(characters) for _ in range(length))