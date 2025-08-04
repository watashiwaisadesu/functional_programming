a="hello"
print(type(a))
a=10
print(type(a))

# In python we only store the reference to an object in memory, not type
# so when we call type(a) we actually going into the address a stores, and getting type of object in memory

a = lambda x: x**2
a(2)
type(a)

