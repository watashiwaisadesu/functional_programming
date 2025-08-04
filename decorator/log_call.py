from typing import Callable
from functools import wraps


def log_call(func: Callable):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f'Calling {func.__name__}')
        return func(*args, **kwargs)
    return wrapper



@log_call
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
