def even_parameters(func):
    def wrapper(*args):
        if any(not isinstance(arg, int) or arg % 2 != 0 for arg in args):
            return "Please use only even numbers!"
        return func(*args)
    return wrapper