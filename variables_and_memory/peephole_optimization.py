# # numeric calculations gets pre calculated
# # sequences length < 20 (str, tuple, list)
#
# def my_func():
#     a =24 * 60
#     b = (1, 2) * 5
#     c = 'abc' * 3
#     d = 'ab' * 11
#     e = 'the quick brown ' * 5
#     f = ['a','b','c'] * 3
#
# print(my_func.__code__.co_consts)
#
# def my_func(e):
#     if e in [1,2,3]:
#         pass
#
# print(my_func.__code__.co_consts)
#
#
# def my_func(e):
#     if e in {1,2,3}:
#         pass
#
# print(my_func.__code__.co_consts)


import string
import time

qwerty = string.ascii_letters

char_list = list(qwerty)
char_tuple = tuple(qwerty)
char_set = set(qwerty)

print(char_list)
print(char_tuple)
print(char_set)


def membership_test(n,container):
    for i in range(n):
        if 'w' in container:
           pass

start = time.perf_counter()
membership_test(100000000, char_list)
end = time.perf_counter()
print(end - start)
start = time.perf_counter()
membership_test(100000000, char_tuple)
end = time.perf_counter()
print(end - start)
start = time.perf_counter()
membership_test(100000000, char_set)
end = time.perf_counter()
print(end - start)


