# # circular reference
import gc
import ctypes

def ref_count(address):
    return ctypes.c_long.from_address(address).value

def object_by_id(object_id: int):
    for obj in gc.get_objects():
        if id(obj) == object_id:
            return "Object found"
    else:
        return "Object not found"


class B:
    def __init__(self, a):
        self.a = a

class A:
    def __init__(self):
        self.b = B(self)

gc.disable()
a = A()

a_id=(id(a))
b_id=(id(a.b))


print("---------------")
print(hex(a_id))
print(hex(b_id))

print("---------------")
print(object_by_id(a_id))
print(object_by_id(b_id))

a = None

print("---------------")
print(ref_count(a_id))
print(ref_count(b_id))

print("---------------")
print(object_by_id(a_id))
print(object_by_id(b_id))

gc.collect()

print("---------------")
print(object_by_id(a_id))
print(object_by_id(b_id))

print("---------------")
print(ref_count(a_id))
print(ref_count(b_id))

print("---------------")
print(ref_count(a_id))
print(ref_count(a_id))
print(ref_count(a_id))

# memory leak


