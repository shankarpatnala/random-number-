import random
import string

def generate_random_string(length=8, digits=True, lowercase=True, uppercase=True):

    pool = ""
    if digits:
        pool += string.digits   # "0123456789"
    if lowercase:
        pool += string.ascii_lowercase  # "abcdefghijklmnopqrstuvwxyz"
    if uppercase:
        pool += string.ascii_uppercase  # "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    if not pool:
        raise ValueError("No character set selected!")

    # Generate random string
    return ''.join(random.choice(pool) for _ in range(length))


# Example usage:
print("Random string (default):", generate_random_string())
print("Random string (digits only):", generate_random_string(length=6, lowercase=False, uppercase=False))
print("Random string (alphabets only):", generate_random_string(length=10, digits=False))
print("Random string (custom mix):", generate_random_string(length=12, digits=True, lowercase=True, uppercase=False))
