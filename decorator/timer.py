
import time
from functools import wraps
from typing import Callable


def timer(func: Callable):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f'Calling {func.__name__}')
        start = time.time()
        res = func(*args, **kwargs)
        end = time.time()
        print("func execution time:", end - start)
        return res
    return wrapper



@timer
def greet(name):
    time.sleep(2)
    return f"Hello, {name}"

greet("Islambek")