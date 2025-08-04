# # print(issubclass(bool, int))
# # help(bool)
# a = 1
# b = True
#
# # print(id(1))
# # print(id(True))
# # print(id(a))
# # print(id(b))
# # print(a is b)
#
# print(a is int(b))
#
# b = (True + True + True)%2
# print(b)
#
# bool(-1)
# bool(200)
# bool(0)
#
# print(id(None),id(False))
# print(True and False)
# print(True or False)
# print(False or False)
# print(100 * False)
# from variables_and_memory.garbage_collection import B
#
# a = {}
# b = set()
# print(bool(a),bool(b))
# # a = {'a':1}
# # b = set(1, 2)
# # print(bool(a),bool(b))
#
# print(bool(None))
#
# a = [1,2,3] # sequence
# # bool for sequences checks for len for numeric types it checks for if not None
# if a: # similar to write a.__bool__() or bool(a)
#     print(a)
# else:
#     print("Nothing")

#
# print(not(A or B) == (not A) and (not B))
# print(not(A and B) == (not A) or (not B))

# operator precedence
#
# # 1. <> == <= => != in is
# # 2. not
# # 3. and
# # 4. or
#
# print(True or True and False)
# print((True or True) and False)
#
# a=1
# b=2
# c=3
# x,y=None,None
# print((a < b) or ((a > c) and (not x))  or y)
#

# boolean operators like 'and' and 'or' are defined to opretate on and return Bool v
s = None
# a =  s or 'N/A'
#
# print(a)
#
# a = 0
# a = a or 1
# print(a)

# print((s and s[0]) or 'abc')
# print(not [1,2])

#
# s = None
# print(s or raise ZeroDivisionError)

print(not 100)