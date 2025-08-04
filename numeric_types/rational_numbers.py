from fractions import Fraction

# help(Fraction)
#
# print(Fraction('22/7'))
# print(Fraction(.125))
# print(Fraction('3.14'))
# #
# x = Fraction(2,3)
# y = Fraction(3,4)
# x = Fraction(1,-4)
# print(type(Fraction(1,-4).numerator))
# print(x+y)
# a=0.1
# b = 0.3
# print(format(a,'0.25f'))

x = Fraction(0.3)
x = x.limit_denominator(100)
print(x)