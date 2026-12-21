# Hàng đợi 2 đâu deque
import queue
from collections import deque

# a = [32, 5425, 54, 65, 7, 658, 69, 35, 25, 6, 145, 43]
# Q = deque()
# for x in a:
#     if x % 2 == 0:
#         Q.appendleft(x)
#     else: Q.append(x)
# print(*Q)

# Trinh thám

# from collections import deque
#
# Q = deque()
# n, k = map(int, input().split())
# a = map(int, input().split())
#
# for i, x in enumerate(a, 1):
#     while len(Q) > 0 and Q[-1][1] <= x:
#         Q.pop()
#
#     Q.append((i, x))
#
#     if i >= k:
#         while i - Q[0][0] >= k:
#             Q.popleft()
#         print(Q[0][1], end=" ")

# # Những con đường về 0
# import  queue
#
# def DFS_BFS(n, Q):
#     out = set()
#     Q.put(n)
#     out.add(n)
#     while Q.qsize() > 0:
#         u = Q.get()
#         for a in range(1, int(u**.5)+1):
#             if u%a == 0:
#                 b = u//a
#                 v = (a-1) * (u//a +1)
#                 if v not in out:
#                     Q.put(v)
#                     out.add(v)
#     out = list(out)
#     out.sort()
#     print(*out)
#
#
# if __name__ == '__main__':
#     Q = queue.Queue()  # queue.lifoQueue()
#     n = int(input())
#     DFS_BFS(n, Q)


# duong di ngan nhat trong me cung

from queue import Queue

Q = Queue()
A = []

n, m = map(int, input().split())
A.append([1] * (m + 2))

for i in range(n):
    a = list(map(int, input().split()))
    A.append([1] + a + [1])

A.append([1] * (m + 2))

sx, sy, fx, fy = map(int, input().split())
A[sx][sy] = 1

Q.put((sx, sy))

while Q.qsize() and A[fx][fy] == 0:
    u, v = Q.get()
    for i, j in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        if A[u + i][v + j] == 0:
            A[u + i][v + j] = A[u][v] + 1
            Q.put((u + i, v + j))

if A[fx][fy] > 0:
    print(A[fx][fy] - 1)
else:
    print(-1)