def type_check(type):
    def decorator(func):
        def wrapper(*args):
            if any(not isinstance(arg, type) for arg in args):
                return "Bad Type"
            return func(*args)
        return wrapper
    return decorator

