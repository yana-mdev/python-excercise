class StoreResults:
    def __init__(self, filename):
        self.filename = filename

    def __call__(self, function):
        def wrapper(*args, **kwargs):
            with open(self.filename, "a") as f:
                result = function(*args, **kwargs)
                f.write(f"Function '{function.__name__}' was called. Result: {result}\n")
            return result
        return wrapper
