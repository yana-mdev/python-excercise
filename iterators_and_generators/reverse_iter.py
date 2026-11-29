class reverse_iter:
    def __init__(self, iterable):
        self.iterable = iterable
        self.current = len(iterable)

    def __iter__(self):
        return self

    def __next__(self):
         self.current -= 1
         if self.current >= 0:
             return self.iterable[self.current]
         else:
             raise StopIteration
