# l=[1,2,3]
# idx=0
# val=10
# while idx<len(l):
#     if l[idx]==val:
#         break
#     idx+=1
# else:
#     l.append(val)
# print(l)

a=0
b=2

while a < 4:
    print('-------------')
    a += 1
    b -= 1
    try:
        a / b
    except ZeroDivisionError:
        print("{0},{1} encountered division by zero".format(a,b))
        break
    finally:
        print("{0},{1} is always executed".format(a,b))

    print("{0},{1} - main loop".format(a,b))
else:
    print("code executed without ziro by devision error")
