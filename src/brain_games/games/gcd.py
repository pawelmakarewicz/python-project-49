import random

DESCRIPTION = "Find the greatest common divisor of given numbers."


def find_gcd(first, second):
    """Euclid's algorithm."""
    while second:
        first, second = second, first % second
    return first


def get_round():
    first = random.randint(1, 100)
    second = random.randint(1, 100)
    question = f"{first} {second}"
    return question, str(find_gcd(first, second))
