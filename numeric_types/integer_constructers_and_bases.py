
#
# a = int("abc", base=16)
# print(a)
#
# a = int("123", base=10)
# print(a)
#
# a = int("101", base=10)
# print(a)
# a = int("101", base=2)
# print(a)
#

# base 2

print(bin(10))
# print(oct(10))
# print(hex(10))


# 232 in base 5
# print(232%5) # 2
# print(232//5)
# (232//5)*5 + 232%5

# print(46//5)
# print(46%5) # 1
# print(9%5)
# print(9//5)


def base_5(n: int,b: int) -> str:
    l = list()

    while n > b-1:
        remainder = n % b
        n = (n // b)
        l.append(remainder)
    else:
        l.append(n)

    l = list(reversed(l))
    new_str = None
    (''.join(['a long string that is not ', 'interned']))
    new_str = ''
    for el in l:
        new_str += str(el)
    return f'0b{new_str}'



print(base_5(10,8))

def encode(digits, digit_map):
    if max(digits) >= len(digit_map):
        raise ValueError("digit_map is not long enough")
    return ''.join([digit_map[d] for d in digits])

print(encode([15,15],'0123456789ABCDEF'))
