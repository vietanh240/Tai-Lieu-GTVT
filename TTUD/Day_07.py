# import queue

# S = queue.LifoQueue()  #Stack
# for x in [4, 7, 2 ,8]: S.put(x)
# print(S.queue[-1])  # Cái số cuối trong mảng
# while not S.empty():
#     print(S.get())

# Khối lượng hóa chất --------------------------------------
#
# from queue import LifoQueue
#
# KL = {'C':12, 'H':1, 'O':16, '(':0}
#
# def sol():
#     S = LifoQueue()
#     for c in input():
#         if c in KL.keys():
#             S.put(KL[c])
#         elif c == ')':
#             t = 0
#             while S.queue[-1] != 0:
#                 t+= S.get()
#             S.queue[-1] = t
#         else:
#             S.queue[-1] *=int(c)
#     print(sum(S.queue))
#
# if __name__ == '__main__':
#     for i in range(int(input())):
#         sol()
# Kiểm tra ngoặc đúng --------------------------------
# from queue import LifoQueue
#
# K = {'(': 0, ')':0, '[': 1, ']':1, '{': 2, '}':2}
#
# def sol():
#     S = LifoQueue()
#
#     for c in input():
#
#         # Gặp ngoặc mở
#         if c == '(' or c == '[' or c == '{':
#
#             # Không được mở ngoặc có mức lớn hơn ngoặc đang mở
#             if not S.empty() and S.queue[-1] < K[c]:
#                 return 'Sai'
#
#             S.put(K[c])
#
#         # Gặp ngoặc đóng
#         else:
#             # Không có ngoặc mở hoặc loại ngoặc không khớp
#             if S.empty() or S.queue[-1] != K[c]:
#                 return 'Sai'
#
#             S.get()
#
#     # Cuối cùng phải không còn ngoặc mở
#     return 'Dung' if S.empty() else 'Sai'
#
#
# if __name__ == '__main__':
#     t = int(input())
#
#     for i in range(t):
#         print(sol())


# Chào đón tận sinh viên K59---------------------------------

# n = int(input())
# a = list(map(int, input().split()))
#
# stack = []
# b = [-1] * n
# left = [-1] * n
#
# for i in range(n):
#     while stack and a[stack[-1]] <= a[i]:
#         stack.pop()
#
#     if stack:
#         left[i] = stack[-1]
#
#     stack.append(i)
#
# stack = []
#
# for i in range(n):
#     while stack and a[stack[-1]] < a[i]:
#         b[stack.pop()] = i
#
#     stack.append(i)
#
# for i in range(n):
#     if left[i] != -1:
#         if b[i] == -1 or i - left[i] <= b[i] - i:
#             b[i] = left[i]
#
# print(*b)


# Hàng đợi --------------------------

# from queue import Queue
# Q = Queue()
# for x in [4, 7, 2, 8]: Q.put(x)
# print(Q.queue)
# print("front", Q.queue[0])
# print("back", Q.queue[-1])
# print(Q.get())
# print(Q.queue)
# print("Q", end =" ")
# while Q.qsize(): print(Q.get(), end = "")


# Bịt mắt bắt dê : Bài toán đặt ra là có n người được đánh số từ 1 đến n và bắt đầu từ người số 1
# cứ đếm đến người thứ k thì loại ra khỏi vòng tròn và lại bắt đầu chơi tiếp từ người thứ k+1 được
# đếm từ 1 cứ tiếp tục như vậy vì đứng thành vòng tròn nên lần lượt sẽ loại hết chỉ còn người cuối cùng.
# Hãy cho biết chỉ số của người cuối cùng là bao nhiêu?
from queue import Queue

Q = Queue()
n, k = map(int, input().split())

for i in range(1, n + 1):
    Q.put(i)

while Q.qsize() > 1:
    for i in range(k - 1):
        Q.put(Q.get())

    Q.get()

print(Q.get())
# -----------------
# class node:
#     def __init__(self, e=0, N=None):
#         self.elem = e
#         self.next = N
#
#
# if __name__ == '__main__':
#     n, k = map(int, input().split())
#
#     # Tạo danh sách liên kết vòng
#     H = node(1)
#     H.next = H
#     tail = H
#
#     for i in range(2, n + 1):
#         new_node = node(i)
#         new_node.next = H
#         tail.next = new_node
#         tail = new_node
#
#     # Tìm người cuối cùng
#     current = H
#     prev = tail
#
#     while current.next != current:
#         # Đếm k - 1 người
#         for i in range(k - 1):
#             prev = current
#             current = current.next
#
#         # Loại current
#         prev.next = current.next
#         current = current.next
#
#     print(current.elem)
