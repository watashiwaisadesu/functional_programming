a ={'a','b','c'}
b= a
a.discard('a')
a.add('h')
print(id(b))
print(id(a))

