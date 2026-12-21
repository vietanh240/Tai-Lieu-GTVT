n, m = map(int, input().split())

edges = []
res = 0

for _ in range(m):
    u, v, w = map(int, input().split())
    edges.append((w, u, v))

edges.sort()

parent = list(range(n + 1))

def find(u):
    while u != parent[u]:
        parent[u] = parent[parent[u]]
        u = parent[u]
    return u

for w, u, v in edges:
    ru, rv = find(u), find(v)
    if ru != rv:
        parent[ru] = rv
        res += w

print(res)


