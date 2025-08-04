# for i, j in [
#     ('a','b'),
#     (1,2),
#     ('c',5)
# ]:
#     print(j)

s = "hello"
for i, c in enumerate(s):
    print(f"{c} at index {i} → id: {id(c)}")
