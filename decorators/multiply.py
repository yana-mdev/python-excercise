def multiply(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return times * func(*args, **kwargs)
        return wrapper
    return decorator
