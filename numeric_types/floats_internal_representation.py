# python float uses C double type of lang C (IEEE 754 double... binary float) also called binary64
# in contrast to int float uses fixed number of bytes -> 8 bytes(644bits) (but python o. have some overhead) (24 bytes)

# 64 bits are used up as follows:
# sign -> 1 bit
# exponent -> 11 bits -> range [-1022,1023] 1.5E-5 = 1.5 * 10**-5
# other is signifact digits (base10 from (0-9))


# 1.2345 5 significant digits
# 1234.5 same
# but
# 1234500000 is 12345 signifact 5 digits * exponent 10**4

# 0.0000012345 is 12345e-50

# .75 is 7/10 and 5/100 in fraction -> 7* 10**-1 + 5 * 10**-2 (2 significant digits)


# Representation in base10
# 123.456 - > 1* 10x2 + 2 * 10x1 + 3 * 10x0 + 4*10x(-1) + 5*10x(-2) + 6*10x(-3) 6 significant digigts

# Coding


from fractions import Fraction

a = Fraction('22/7')
print(float(a))

print(0.1)
print(format(.1,'.25f'))

a = .1 + .1 + .1
b =.3

print(a == b)
print(format(a,'.25f'))
print(format(b,'.25f'))
