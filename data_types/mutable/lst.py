#
# '''
# В Python список — это просто набор ссылок на объекты в памяти. Когда ты создаёшь список x = [1, 2, 3], Python хранит в x не сами числа, а ссылки на них.
#
# Если ты сделаешь копию списка:
#
# python
# Copy
# Edit
# y = x.copy()
# то создаётся новый список, но он ссылается на те же самые объекты, что и x. То есть x и y — это разные списки, но их элементы (например, x[0] и y[0]) — это одни и те же объекты.
#
# Если ты меняешь x[0] на новое значение (x[0] = 5), то это не повлияет на y, потому что ты просто поменял ссылку у x, а y остался со старой.
#
# Но если внутри списка лежит изменяемый объект, например, другой список:
#
# python
# Copy
# Edit
# x = [[1, 2], [3, 4]]
# y = x.copy()
# и ты сделаешь x[0].append(999), то изменение будет видно и в y, потому что x[0] и y[0] указывают на один и тот же вложенный список.
#
# Чтобы скопировать всё полностью, включая вложенные объекты, используют:
#
# python
# Copy
# Edit
# import copy
# y = copy.deepcopy(x)
# Так ты получишь полностью независимую копию.
# '''
#
# x = [1,2,3]
#
# def changelist(li):
#     li.append(1000)
#
# def copyList(li):
#     newLst = li[:]
#     newLst.append(999)
#     return newLst
#
# y = copyList(x)
# print(x is y)
# print(f"id of x list: {id(x)}")
# print(f"id of y list: {id(x)}")
# print("x and y are two different lists in memory but their data is referencing one node in memory")
# print(x[0] is  y[0])
#
# print(id(x[0]))
# print(id(x[0]))
#
# print(x[0] is y[0])
# print(y[0])
# print(id(x[0]))
#
# # До:
# # x[0] → 1
# # y[0] → 1
# # После:
# # x[0] → 5 (теперь x[0] ссылается на другой объект — 5)
# # y[0] → всё ещё 1 (не изменился)
#
#
# # разве список не хранит просто ссылку на следующий элемент?"
# # Нет, в Python список — это НЕ связанный список (не linked list).
# # Это динамический массив (динамический C-массив внутри CPython), который:
# #
# # Хранит массив ссылок на элементы.
# #
# # Не хранит указатели "вперёд/назад" как связанный список.
#
# print("-----")
# import gc
#
# x = [10, 20, 30]
#
# referents = gc.get_referents(x)
#
# for i, obj in enumerate(referents):
#     print(f"x[{i}] -> id: {id(obj)}, value: {obj}")
#

courses = ['His','Math','English','Russian']
courses_2 = ['Chemistry','Biology']
# courses.insert(0,courses_2)
courses.extend(courses_2)
print(courses)