from collections.abc import Callable


def count_calls(func: Callable):
    count = 0
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"Вызовов: {count}")
        return func(*args, **kwargs)
    return wrapper


@count_calls
def add(a, b):
    return a + b

add(1, 2)
add(3, 4)
add(5, 6)
# Вызовов: 3
