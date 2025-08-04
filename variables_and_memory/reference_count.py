# import time
import sys

# my_var = 1000000000000000000000
# other_var = 1000000000000000000000
# print(id(other_var))
# print(id(my_var))
#
#
# my_var = None
# other_var = None
# print("--------------------")
# print(id(other_var))
# print(id(my_var))
#
# my_var = 1000000000000000000000
# other_var = 1000000000000000000000
# # time.sleep(3)
# print("--------------------")
# print(id(other_var))
# print(id(my_var))
#
# print(sys.getrefcount(1000000000000000000000))

# they are same
# so here actually 10 is reference to an object in heap
# my var is just assigned that reference

l = [1,3,4]
# id(l)
print(sys.getrefcount(l))