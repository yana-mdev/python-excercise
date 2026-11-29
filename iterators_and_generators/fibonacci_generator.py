def fibonacci():
    current = 0
    next = 1
    while True:
        yield current
        current, next = next, current + next
