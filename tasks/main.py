from typing import TypeVar, Callable, Iterable, Optional
#
T = TypeVar('T')

# Always O[N] time complexity
# def get_first_matching_object(predicate = Callable[[T],bool], objects=Iterable[T]):
#     matching_objects = [obj for obj in objects if predicate(obj)]
#     if matching_objects:
#         object = matching_objects[0]
#         return object
#     return None

# get_first_matching_object(lambda x: x == 1, objects=[1,2,3,4])
#

# we should avoid mutable sending
# def get_first_matching_object(objects: Optional[Iterable[T]] = None):  # ❌ плохой аргумент
#     print("Before:", objects)
#     if objects is None:
#         objects = []
#     # Мутируем список
#     objects.append(999)
#     print("After:", objects)
#     if objects:
#         print("ID of list:", id(objects))
#         return objects
#
#     return None
#
# lst1 = [2, 2, 3]
# lst2 = [2, 2, 3, 5]
#
# print("---0")
# get_first_matching_object(objects=lst1)
# print("---1")
# get_first_matching_object(None)
# print("---2")
# get_first_matching_object()
# print("---3")
# get_first_matching_object()
# print("---4")
# get_first_matching_object(matching_objects=lst1)
# print("---5")
# get_first_matching_object()


# O(N)
def get_first_matching_object(predicate = Callable[[T],bool], objects=Iterable[T]):
    for obj in objects:
        if predicate(obj):
            return obj
    return None

get_first_matching_object(lambda x: x == 7, objects=[1,2,3,4,5,6,7,8,8,9])

# from typing import List, Optional

# O(log N)
# def binary_search(target: int, data: List[int]) -> Optional[int]:
#     left, right = 0, len(data) - 1
#
#     while left <= right:
#         mid = (left + right) // 2
#         if data[mid] == target:
#             return data[mid]  # либо return mid
#         elif data[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1
#
#     return None
#
#
# # ✅ Тест
# result = binary_search(7, [1, 2, 3, 4, 5, 6, 7, 8, 9])
# print(result)  # 7

