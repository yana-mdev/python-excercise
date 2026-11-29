import itertools

def possible_permutations(numbers):
    for perm in itertools.permutations(numbers):
        yield list(perm)

