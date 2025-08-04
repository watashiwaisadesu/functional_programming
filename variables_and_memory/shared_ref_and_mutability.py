# a = 10
# b = a
#
# print(hex(id(a)))
# print(hex(id(b)))
# print('------------')
# a = 15
#
# print(hex(id(a)))
# print(hex(id(b)))
# print(a)
# print(b)


a = None
b = None
c = None
if a is b and \
        b is c:
    print("True")