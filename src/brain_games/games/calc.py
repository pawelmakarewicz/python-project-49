import random

DESCRIPTION = "What is the result of the expression?"
OPERATORS = ("+", "-", "*")


def calculate(left, operator, right):
    match operator:
        case "+":
            return left + right
        case "-":
            return left - right
        case "*":
            return left * right
        case _:
            raise ValueError(f"Unknown operator: {operator}")


def get_round():
    left = random.randint(1, 50)
    right = random.randint(1, 50)
    operator = random.choice(OPERATORS)
    question = f"{left} {operator} {right}"
    return question, str(calculate(left, operator, right))
