# # a='hello'
# # b='hello'
# #
# # print(id(a), id(b))
#
# a = '@hello world!___asd   sd @#'
# b = '@hello world!___asd   sd @#'
#
# print(id(a), id(b))
# print('--------------')
#
# def f():
#     a = '@hello world!___asd   sd @#'
#     b = '@hello world!___asd   sd @#'
#     return a, b
#
# print(f.__code__.co_consts)
# print('--------------')
#
# a = ''.join(['@hello ', 'world!___asd   sd @#'])
# b = ''.join(['@hello ', 'world!___asd   sd @#'])
#
# print(id(a), id(b))
# print(a == b)  # True
# print(a is b)  # False
#
# import sys
#
# print('--------------')
#
# a = sys.intern(''.join(['@hello ', 'world']))
# b = sys.intern(''.join(['@hello ', 'world']))
#
# print(id(a), id(b))
# print(a == b)  # True
# print(a is b)  # False
#

import time

def compare_using_equals(n: int):
    start = time.time()
    a = (''.join(['a long string that is not ', 'interned'])) * 20000000
    b = (''.join(['a long string that is not ', 'interned'])) * 20000000
    for i in range(n):
        if a==b:
            pass
    end = time.time()
    print(f"{end - start:.5f}")

def compare_using_interning(n: int):
    start = time.time()
    a = 'a long string that is not ' * 200000000
    b = 'a long string that is not ' * 200000000
    for i in range(n):
        if a is b:
            pass
    end = time.time()
    print(f"{end - start:.5f}")

# compare_using_equals(100)
compare_using_interning(1000000000)