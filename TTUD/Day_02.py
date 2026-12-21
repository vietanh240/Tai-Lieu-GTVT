
# ======================== if - else ============================

# if btlogic1 : A1
# elif btlogic1 : A2
# else B
import sys

# btlogic ? A : B

# n = int(input("Nhập n: "))
# if(n%2 == 0):
#     print("%d Chẵn"%n)
# else:
#     print("%d Lẻ"%n )

# n = int(input());
# print("Chẵn") if n%2==0 else print("Lẻ")

# VD1. Ghép hình
# a, b = map(int, input("Nhập a, b: ").split())
# c, d = map(int, input("Nhập c, d: ").split())
# if a < b:
#     a,b = b,a
# if c < d:
#     c,d = d,c
# print("YES" if a == c == b + d else "NO")

# VD2.Làm bài tập
#  cách giải (min của bd - đi max ac)
# a, b, c, d = map(int, input().split())
# # a, b, c, d = map(int, sys.stdin.readline().split())
#
# u = min(b, d) - max(a, c)
# print(0 if u < 0 else u)


#  VD3: Giải phương trình bậc 2
# a, b, c = map(float, input("Nhập a, b, c: ").split())
# b/=2
# d = b**2 - a*c
# if a == b == c == 0:
#     print("Vô số nghiệm ")
# elif a == b == 0 or d < 0: print("Vô nghiệm ")
# elif a == 0: print("%.3f"%(c/2/b))  # c/2/b = c/2b
# elif d == 0: print("%.3f"%(b/a))
# else:
#     d = d**0.5
#     x1 = (b-d)/a
#     x2 = (b+d)/a
#     if x1 > x2:
#         x1, x2 = x2, x1
#     print("%.3f\n%.3f"%(x1, x2))

# ======================== Vòng for ============================

# for i in A : B

# VD: Tổng tích vô hướng
# a = list(map(int, input().split()))
# n = len(a)
# b = range(n, 0, -1)
# s = 0
# for u, v in zip(a, b):
#     s += u * v
# print(s)

# a ="anhta"
# b = [4, 7, 2, 8, 1,6, 5, 2]
# c = list(zip(a, b))
# print(c)


# a= [4, 7, 2, 8]
# for i,x in enumerate(a):
#     print(i,x)

# a = [254, 5,55 ,45, 5, 33, 6,4]

# ========================================================
# VD. Đếm trên dãy số
# 1. Đếm số không chia hết cho 3
# 2. Đếm số chính phương
# 3. Đếm cặp đứng cạnh nhau: số sau chia hết cho số trước
# 4. Đếm cặp có cùng tính chẵn lẻ
# 5. Đếm bộ 3 liên tiếp tăng dần

# # C1
# import math
# from pprint import pprint
#
# n = int(input())
# a = list(map(int, input().split()))
#
# # 1. Đếm số không chia hết cho 3
# dem1 = 0
# for x in a:
#     if x % 3 != 0:
#         dem1 += 1
#
# # 2. Đếm số chính phương
# dem2 = 0
# for x in a:
#     if x >= 0:
#         can = int(math.sqrt(x))
#         if can * can == x:
#             dem2 += 1
#
# # 3. Đếm cặp đứng cạnh nhau: số sau chia hết cho số trước
# dem3 = 0
# for i in range(n - 1):
#     if a[i] != 0 and a[i + 1] % a[i] == 0:
#         dem3 += 1
#
# # 4. Đếm cặp có cùng tính chẵn lẻ
# dem4 = 0
# for i in range(n):
#     for j in range(i + 1, n):
#         if a[i] % 2 == a[j] % 2:
#             dem4 += 1
#
# # 5. Đếm bộ 3 liên tiếp tăng dần
# dem5 = 0
# for i in range(1, n - 1):
#     if a[i - 1] < a[i] < a[i + 1]:
#         dem5 += 1
#
# print(dem1)
# print(dem2)
# print(dem3)
# print(dem4)
# print(dem5)

# ============================
# # C2
# def scp(n):
#     if n < 0:
#         return 0
#     return n == int(n**.5)**2
#
# n = int(input())
# a = list(map(int, input().split()))
#
# b = len([x for x in a if x % 3 != 0])
# c = len([x for x in a if scp(x)])
#
# d = len([1 for x, y in zip(a, a[1:]) if x != 0 and y % x == 0])
#
# e = len([1 for x in a if x % 2 == 0])
# g = n - e
#
# f = [1 for x, y, z in zip(a, a[1:], a[2:]) if x < y < z]
#
# print(b)
# print(c)
# print(d)
# print(e*(e-1)//2 + g*(g-1)//2)
# print(len(f))

##### MA TRẬN  ######

A = []
n = 0

def nhap():
    global A, n
    A = []
    for i in range(n):
        a = list(map(int, input().split()))
        A.append(a)

def tong(u, v):
    global A, n
    s = 0
    for i in range(n):
        j = i - u + v
        if 0 <= j < n:
            s += A[i][j]
    return s

def gtnn(u, v):
    global A, n
    s = 10**4 + 1
    for i in range(n):
        j = u + v - i
        if 0 <= j < n:
            s = min(s, A[i][j])
    return s

if __name__ == '__main__':
    n, q = map(int, input().split())
    nhap()
    for i in range(q):
        u, v = map(int, input().split())
        print(tong(u - 1, v - 1), gtnn(u - 1, v - 1))