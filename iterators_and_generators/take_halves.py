def solution():
    def integers():
        num = 1
        while True:
            yield num
            num += 1

    def halves():
        for i in integers():
            yield i / 2


    def take(n, seq):
        result = [next(seq) for _ in range(n)]
        return result

    return take, halves, integers