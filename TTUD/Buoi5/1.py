import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    edges = []
    for i in range(m):
        u, v, w = (int(x) for x in data[2 + 3 * i:5 + 3 * i])
        edges.append((w, u, v))
    edges.sort()  # Kruskal: xét cạnh theo trọng số tăng

    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    tong, so_canh = 0, 0
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:  # không tạo chu trình thì chọn cạnh
            parent[ru] = rv
            tong += w
            so_canh += 1
            if so_canh == n - 1:
                break
    print(tong)

main()
