from time import sleep
from typing import Callable
from functools import wraps, lru_cache
import time
#
# def empty_decorator(func: Callable):
#     @wraps(func)
#     def wrapper():
#         start: int  = int(time.time())
#         res =  func()
#         end: int = int(time.time())
#
#         print(f"executing took {end-start} seconds")
#         return res
#     return wrapper
#
#
# def my_func():
#     sleep(2)
#     return 123
#
# my_func = empty_decorator(my_func)
# print(my_func())

#
# def limit_decorator(times: int):
#     def wrapper(func: Callable):
#         def inner(*args, **kwargs):
#             nonlocal times
#             while True:
#                 if times <= 0:
#                     start_time=time.time()
#                     print(f"times: {times}")
#                     res = func(*args, **kwargs)
#                     end_time = time.time()
#                     print(f"func execution time: {end_time - start_time}")
#                     return res
#                 print(f"times left: {times}")
#                 times -= 1
#         return inner
#     return wrapper
#
# def my_func():
#     sleep(2)
#     return 123
#
# f = lru_cache()(my_func)
# my_func = limit_decorator(3)(f)
# my_func()
# my_func()
# my_func()
# import asyncio
from async_lru import alru_cache
#
# def decorator(func: Callable):
#     async def wrapper():
#         start: int  = int(time.time())
#         res =  await func()
#         end: int = int(time.time())
#         print(f"executing took {end-start} seconds")
#         return res
#     return wrapper
#
#
# async def my_func():
#     await asyncio.sleep(3)
#     print("done")
#
# f = alru_cache(my_func)
# my_func = decorator(f)
# asyncio.run(my_func())
# asyncio.run(my_func())
# asyncio.run(my_func())

print(alru_cache())