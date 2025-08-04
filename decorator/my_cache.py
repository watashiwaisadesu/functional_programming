from functools import wraps
from typing import Callable, Dict
import time



def my_cache(func: Callable):
    cache = {}
    # def wrapper(func: Callable):
    #     def inner(*args, **kwargs):
    #         res = func(*args, **kwargs)
    #         objects[func.__name__]=res
    #         return res
    #     return inner

    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, frozenset(kwargs.items()))
        print(f"key:{key}")

        print(f"cache:{cache}")
        if key in cache:
            print(f"From cache!: {cache[key]}")
            return cache[key]
        print("Computing...")
        res = func(*args, **kwargs)
        cache[key] = res
        return res
    return wrapper


@my_cache
def get_products(products: Dict):
    time.sleep(2)
    return products


products = {
    'Banana':2,
    'Apple':3,
    'Carrot':4,
}
products_2 = {
    'Banana':2,
    'Apple':3,
    'Carrot':4,
}
get_products(products)
get_products(products)
get_products(products_2)

