import heapq

n = int(input())
heap = []
tong = 0

A = []
for i in range(n+1):
    A.append([])
for _ in range(n):
    t, v = map(int, input().split())
    A[min(t, n)].append(v)

for g in range(n, 0, -1):
    for v in A[g]:
        heapq.heappush(heap, -v)
    if heap:
        tong += -heapq.heappop(heap)
print(tong)



