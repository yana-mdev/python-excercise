class dictionary_iter:
    def __init__(self, dictionary):
        self.dict_tuple = tuple(dictionary.items())
        self.current_index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current_index < len(self.dict_tuple):
            i = self.current_index
            self.current_index += 1
            return self.dict_tuple[i]
        else:
            raise StopIteration()