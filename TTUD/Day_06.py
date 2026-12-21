import itertools
from tokenize import Single

# Sinh hoán vị
# ---------------------------- HÀM --------------------------------
def ktra(p):
    return all( (u+v) % 4 !=0 for u,v in zip( p, p[1:] ) )


# ------------------------------------------------------------------

# a = [4, 7, 2 ,8]
# b = "abcd"
# c = "AN BINH CHI".split()
# P = itertools.permutations(c)
#
# for p in P:
#     print(p)

# Bài 1: Liệt kê hoán vị(Tổng 2 số liền kề ko chia hết cho 4)

# n = int(input())
# dem = 0
# P = itertools.permutations(range(1, n+1))  # Tạo tất cả các hoán vị của các số từ 1 đến n
# for p in P:  # Vòng lặp duyệt qua từng hoán vị p có trong tập hợp P
#     if ktra(p):
#         print(*p, sep="")  # In các phần tử của hoán vị p ra màn hình, dấu * để mở rộng tuple/list, và sep="" giúp in các số liền nhau không có khoảng trắng
#         dem+=1
# print("Tổng số bộ là: ",dem)


# Thuật toán quay lui cho bài toán hoán vị 4

# d = [1]*100
# n = 0
# dem = 0
# def TRY(x):
#     global d, n , dem
#     if len(x) == n:
#         print(*x)
#         dem+=1
#         return
#     for i in range(1, n+1):
#         if d[i] == 1 and (x == [] or (x[-1]+i) %4 !=0):
#             d[i] = 0
#             TRY(x+[i])
#             d[i] = 1
#
# if __name__ == '__main__':
#     n = int(input())
#     TRY([])
#     print(dem)

# Bài 2: Hai tam giác

from itertools import permutations
# def tg(a):
#     return sum(a) > 2*max(a)
# def ktra(p):
#     return tg(p[:3]) and tg(p[3:])
# def sol():
#     a = list(map(int, input().split()))
#     P = permutations(a)
#     for p in P:
#         if ktra(p):
#             return "YES"
#         return "NO"
#
# if __name__ == '__main__':
#     for i in range(int(input())): print(sol())
#
# # in xâu hình Sin
# from itertools import permutations
# def dem(a):
#     return sum(x<y>z for x, y, z in zip(a, a[1:], a[2:]))
#
# if __name__ == '__main__':
#     n, m, k = map(int, input().split())
#     a= 'a'* n+'b'*m+'c'*k
#     res = 0
#     for p in permutations(a):
#         res = max(res, dem(p))
#     print(res)

# *****************************************************************

# Sinh tổ hợp
from itertools import combinations
# # a = [4, 7, 2 , 8]
# a = "HaNoi"
# C=list(combinations(a,2))
# print(C)

#  Lượng nước -------------------------------------------------

# lấy max cột trái và phải trừ i min của a[i] // min(L[i-1], R[i+1]) - a[i]

from itertools import accumulate
n= int(input())
a= list(map(int, input().split()))# a= [4, 7, 2, 8, 1, 6]

L = list(accumulate(a, lambda x, y: max(x, y)))
R = list(accumulate(a[::-1], lambda x, y: max(x, y)))[::-1]
s= 0
for x,y, z in zip(L, a[1:], R[2:]):
    s+= max(min(x, z) -y, 0)
print(s)






