def vowel_filter(func):
    def wrapper():
        result = func()
        return [el for el in result if el.lower() in 'aeiouy']
    return wrapper