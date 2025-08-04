# they are not same object in memory
# because i use exactly same name x for 'str5' which is completely different object in memory
# we lose reference to x ='str'

# CPython uses reference counting:
# As soon as there are zero references to an object, it's immediately deallocated (in most cases).
# we cant see it gc because str, int,float, tuple are in intern pool

#
# x = 'str'
# print(x)
# print(id(x))  # ID in memory
# id_of_old_x=id(x)
# print(hex(id(x)))
#
# x += '5'
# print(x)
# print(id(x))
# id_of_new_x=id(x)
# print(hex(id(x)))


print("""adsfafds
afdasfm""")


