# a = 0.1 + 0.1 + 0.1
# b =0.3
# print(b == a) # False

# we math.isclose

# from math import isclose
# # help(isclose)
# #
# # x = 10.1 + 10.1 + 10.1
# # y =30.3
# # print(isclose(x,y))
#
# x = 123456789.01
# y = 123456789.02
# print(isclose(x,y))
#
# x = 0.01
# y = 0.02
# print(isclose(x,y))

from math import trunc, floor, ceil

# print(trunc(10.3))
# print(trunc(10.5))
# print(trunc(-10.3))
# print(trunc(-10.5))
print(trunc(-10.9))
#
# print(floor(-10.3))
# print(floor(-10.5))
print(floor(-10.9))
print(int(-10.9))

# print(ceil(10.3))
# print(ceil(10.5))
# print(ceil(10.9))