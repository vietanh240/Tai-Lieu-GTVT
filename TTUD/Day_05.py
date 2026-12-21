# # VD1: Dãy fibonaci vô hạn
# def fibonaci_vo_han():
#     a, b = 0, 1
#     while True: # Không có điều kiện dừng
#         yield a
#         a, b = b, a+b
#
# gen = fibonaci_vo_han()
# for _ in range(10):
#     print(next(gen), end = " ")
#
# # VD2: Sinh số nguyên tố
# def sinh_so_nguyen_to():
#     n = 2
#     da_tim = []
#     while True:
#         if all(n % p != 0 for p in da_tim if p * p <= n):
#             da_tim.append(n)
#             yield n
#         n +=1
#
# gen = sinh_so_nguyen_to()
# muoi_so_nt_dau = [next(gen) for _ in range(10)]
# print(muoi_so_nt_dau)

# # dictionary và phương pháp đếm
# D = {2 : 3, 4: "abc", "mua": "nghi hoc", (3,4):[12, 743, 543]}
# print(D)
# print(D.items())
# print(D.keys())
# print(D.values())
# print(D['mua'])
# print(D.get(0))

# # Mã vung dien thoai
# D={61:"Brasilia",71:"Salvador",11:"Sao Paulo",21:"Rio de Janeiro",32:"Juiz de Fora",
#    19:"Campinas",27:"Vitoria",31:"Belo Horizonte"}
# print(D.get(int(input()),"DDD nao cadastrado"))

# # a="sdgjlkjewkltjlkfdjsl"
# # a=[4,7,2,8,4,8,3,2,1,6]
# input()
# a= list(map(int, input().split()))
# D={}
# for x in a: D[x]=D.get(x,0)+1
# # print(D.items())
# for k in sorted(D.keys()): print(k,D[k])

# # Đếm cột điện
# from collections import Counter
#
# from Day_03 import res
#
# n = int(input())
# a = list(map(int, input().split()))
# D =  Counter(a)
# s= sum(x*(x-1) for x in D.values())
# print(s//2)
#
#
# x = "R213425367586970"
# chan = x[0]
# co = int (x[1:])

# R, L = {}, {}
# for i in range(int(input())):
#     x = input()
#     z = int(x[1:])
#     if x[0] == "L":
#         L[z] = L.get(z, 0) + 1
#     else:
#         R[z] = R.get(z, 0) + 1
# res = 0
# for k, v in L.items():
#     res += min(v, R.get(k, 0))
# print(res)

n = int(input())
a = list(map(int, input().split()))

d = {}
left = 0
res = 0

for right in range(n):
    x = a[right]

    if x in d and d[x] >= left:
        left = d[x] + 1

    d[x] = right
    res = max(res, right - left + 1)

print(res)