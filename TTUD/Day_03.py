
# while btlogic : A

# ======================================
#1. Ước chung lớn nhất
# a, b = map(int, input().split())
# while b!=0:
#     a, b = b, a%b
# print(a)

# 2. BCNN
# while True:
#     a, b = map(int, input().split())
#
#     if a == 0 and b == 0:
#         break
#
#     c = a * b
#
#     while b != 0:
#         a, b = b, a % b
#
#     print(a, abs(c) // a)
# ======================================
# Kiểu cấu trúc

# from collections import namedtuple
# Diem = namedtuple("Point", "x y")
# A = Diem(3, 4)
# print(A.x, A.y)
# print(A)

# from collections import namedtuple
# Diem = namedtuple("Diem", "x y")
# n = int(input())
# A = set()
# ok = "YES"
# for i in range(n):
#     x, y = map(int, input().split())
#     p = Diem(x, y)
#     if p in A:
#         ok = "NO"
#     A.add(p)
# print(ok)

# Chu vi và diện tích đa giác lồi
# from collections import namedtuple
# Diem = namedtuple("Diem", "x y")
#
# def kc(A,B):
#     return ((A.x - B.x)**2 + (A.y - B.y)**2)**0.5
#
# def dt(A,B):
#     return A.x * B.y - A.y * B.x
#
# def tong(A, f):
#     s = 0
#     for u, v in zip(A, A[1:] + A[:1]):
#         s+=f(u,v)
#     return s
#
# if __name__ == '__main__':
#     n = int(input())
#     A = []
#     for i in range(n):
#         x,y = map(int, input().split())
#         A.append(Diem(x,y))
#     print("%.3f\n%.3f"%(tong(A,kc), abs(tong(A,dt))/2))


# Trao giải chung kết marathon
import collections
sv = collections.namedtuple("sv", "ten diem")
D = []
K = []
n = int(input())

for i in range(n):
    t, d, k = input().rsplit(" ", 2)
    if k == "DDT":
        D.append(sv(t, int(d)))
    else:
        K.append(sv(t, int(d)))

D.sort(key=lambda x: x.diem, reverse=True)

print("Giai nhat :%s" % D[0].ten)
print("Giai nhi :%s" % D[1].ten)
print("Giai ba :%s" % D[2].ten)

gt = max(K, key=lambda x: x.diem)
print("Giai giao luu :%s" % gt.ten)

# Hàm trong PY=============================================

# def maxmin(a, b):
#     x = a if a > b else b
#     y = a + b - x
#     return x, y
#
# a, b = maxmin(222, 444)
#
# print(a)
# print(b)

# ========================================

# def dem(x):
#     if x < 0:
#         return 0
#     return 1 if x == 0 else 2
#
#
# if __name__ == '__main__':
#     a, b, c = map(float, input().split())
#
#     b /= -2
#     d = b * b - a * c
#
#     if a == b == c:
#         res = -1
#
#     elif a == b == 0 or d < 0:
#         res = 0
#
#     elif a == 0:
#         res = dem(c / 2 / b)
#
#     elif d == 0:
#         res = dem(b / a)
#
#     else:
#         res = dem((b + d**0.5) / a) + dem((b - d**0.5) / a)
#
#     print(res)
#
# # Đếm ngày
#
# def nhuan(y):
#     return y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)
#
#
# def ngay_thang(m, y):
#     if m == 2:
#         return 29 if nhuan(y) else 28
#
#     if m in [4, 6, 9, 11]:
#         return 30
#
#     return 31
#
#
# d1, m1, y1 = map(int, input().split("/"))
# d2, m2, y2 = map(int, input().split("/"))
#
# res = 0
#
# while (d1, m1, y1) != (d2, m2, y2):
#     res += 1
#     d1 += 1
#
#     if d1 > ngay_thang(m1, y1):
#         d1 = 1
#         m1 += 1
#
#         if m1 > 12:
#             m1 = 1
#             y1 += 1
#
# print(res)
