from decimal import Decimal
import decimal
import sys

# decimal.getcontext().rounding = decimal.ROUND_HALF_UP
# print(decimal.getcontext())
#
# print(decimal.getcontext().rounding,'--', decimal.getcontext().prec)
#
g_ctx = decimal.getcontext()
# print(id(g_ctx) == id(decimal.getcontext()))
#

# print(type(g_ctx))
# print(type(decimal.localcontext()))
#
#
# x = Decimal('1.25')
# y = Decimal('1.35') # we could save floats but in that case 0.1 which is actually 0.10000000000000555  Decimal will store exactly that number!!
# print(y)
# with decimal.localcontext() as ctx:
#     print(type(ctx))
#     ctx.prec = 6
#     ctx.rounding = decimal.ROUND_HALF_UP
#     print(round(x, 1))
#     print(round(y, 1))
#
# print(round(x, 1))
# print(round(y, 1))



# as you remember how we store floats first bit is sign second is expnonent and third is actually number
# we can defina Decimals likewise

# 3.14
# c = Decimal((0,(3,1,4),-2))
# print(c)

# context prec affect math operations
# doesnt affect constructor
# g_ctx.prec = 2
# x = Decimal('0.12345')
# y = Decimal('0.12345')
# c = x+y
# print(c)
#
# with decimal.localcontext() as ctx:
#     ctx.prec = 1
#     ctx.rounding = decimal.ROUND_HALF_UP
#     d = +c
#     print(d)

a = 3.1415
b = Decimal('3.1415')
print(sys.getsizeof(a))
print(sys.getsizeof(b))


import time

def run_float(n=1):
    for i in range(n):
        a = 3.1415

def run_decimal(n=1):
    for i in range(n):
        a = Decimal('3.1415')

n =10_000_000
start = time.time()
run_float(n)
end = time.time()
print(f"float creation: {end - start}")

start = time.time()
run_decimal(n)
end = time.time()
print(f"decimal creation: {end - start}")


def run_float(n=1):
    a = 3.1415
    for i in range(n):
        a + a

def run_decimal(n=1):
    a = Decimal('3.1415')
    for i in range(n):
       a + a

n =10_000_000
start = time.time()
run_float(n)
end = time.time()
print(f"float operation: {end - start}")

start = time.time()
run_decimal(n)
end = time.time()
print(f"decimal operation: {end - start}")

import math
n=5_000_000

def run_float(n=1):
    a = 3.1415
    for i in range(n):
        math.sqrt(a)

def run_decimal(n=1):
    a = Decimal('3.1415')
    for i in range(n):
       a.sqrt()

start = time.time()
run_float(n)
end = time.time()
print(f"float sqrt: {end - start}")

start = time.time()
run_decimal(n)
end = time.time()
print(f"decimal sqrt: {end - start}")

