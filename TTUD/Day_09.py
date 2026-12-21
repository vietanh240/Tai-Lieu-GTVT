# Hàng đợi ưu tiên và ứng dụng ----------------------

# from queue import PriorityQueue
#
# class item:
#     def __init__(self, e):
#         self.elem = e
#
#     def __lt__(self, other):
#         return self.elem > other.elem
#
# Q = PriorityQueue()
#
# a = [1, 2, 3, 4, 100, 6, 74, 81, 19, 10, 11, 12, 13, 14, 15]
#
# for x in a:
#     Q.put(item(x))
#
# while Q.qsize() > 0:
#     print(Q.get().elem, end=" ")

# print("\n")
#
# for x in a:
#     Q.put(-x)
# while Q.qsize() > 0:
#     print(-Q.get(), end=" ")

# Sắp xếp có điều kiện  ------------------------------
from queue import PriorityQueue

class item:
    def __init__(self, e):
        self.elem = e
    def __gt__(self, other):
        if self.elem % 3 != other.elem % 3:
            return self.elem % 3 > other.elem % 3
        #if self.elem % 2 != 0: return self.elem < other.elem
        return self.elem > other.elem

Q = PriorityQueue()
#a = [524, 74, 7, 75, 125, 453, 24, 56, 5, 73]
n = int(input())
a = list(map(int, input().split()))
for x in a:
    Q.put(item(x))
while Q.qsize() > 0:
    print(Q.get().elem, end=" ")


# Nối thanh kim loại
from queue import PriorityQueue

Q = PriorityQueue()
res = 0
n = input()
for x in map(int, input().split()):
    Q.put(item(x))
while Q.qsize() > 0:







