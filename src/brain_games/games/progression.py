import random

DESCRIPTION = "What number is missing in the progression?"
MIN_LENGTH = 5
MAX_LENGTH = 10


def make_progression(start, step, length):
    return [start + index * step for index in range(length)]


def get_round():
    start = random.randint(1, 50)
    step = random.randint(1, 10)
    length = random.randint(MIN_LENGTH, MAX_LENGTH)
    progression = make_progression(start, step, length)

    hidden_index = random.randrange(length)
    correct_answer = str(progression[hidden_index])
    shown = [str(number) for number in progression]
    shown[hidden_index] = ".."
    return " ".join(shown), correct_answer
