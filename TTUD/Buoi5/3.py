#Nhom ban (tichpxnhomban)
#Dung DSU: moi quan he (u,v) thi gop 2 nhom lai
#Sau khi gop xong, dem so sinh vien cua moi nhom bang tu dien cnt
#So khu vuc = so nhom, khu vuc dong nhat = nhom co nhieu nguoi nhat
n, m = map(int, input().split())

parent = list(range(n + 1))

def find(u):
    while u != parent[u]:
        parent[u] = parent[parent[u]]
        u = parent[u]
    return u

for _ in range(m):
    u, v = map(int, input().split())
    ru, rv = find(u), find(v)
    if ru != rv:
        parent[ru] = rv

cnt = [0] * (n + 1)          # cnt[r]: so nguoi cua nhom co goc r
for i in range(1, n + 1):
    cnt[find(i)] += 1

khuvuc = 0
dongnhat = 0
for i in range(1, n + 1):
    if cnt[i] > 0:           # i la goc cua mot nhom
        khuvuc += 1
        dongnhat = max(dongnhat, cnt[i])

print(khuvuc)
print(dongnhat)