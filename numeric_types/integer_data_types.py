# 253
# in base 10  (0-9)
# 2 * 10^2 + 1 * 10^1 + 3* 10^0

# in base 2  (11111101)
# 1 * 2⁷ + 1 * 2⁶ + 1 * 2⁵ + 1 * 2⁴ + 1 * 2³ + 1 * 2² + 0 * 2¹ + 1 * 2⁰
# a = 1 + 0 + 4 + 8 + 16 + 32 + 64 + 128
# print(a)

# import sys
#
# print(sys.getsizeof(0))
# print(sys.getsizeof(1))
# print(sys.getsizeof(2**10000))

import time

def calc(a):
    for i in range(100_000_000):
        a * 2

start = time.perf_counter()
calc(2**1000)
end = time.perf_counter()
print(end - start)
