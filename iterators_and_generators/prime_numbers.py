from math import sqrt

def get_primes(list_of_integers):
    for number in list_of_integers:
        if number < 2:
            continue

        for i in range(2, int(sqrt(number)) + 1):
            if number % i == 0:
                break
        else:
            yield number