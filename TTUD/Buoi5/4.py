import queue

def BFS(n, m, k, Q):
    out = set()
    Q.put((0, 0, 0))          # (x, y, số bước)
    out.add((0, 0))
    while Q.qsize() > 0:
        x, y, d = Q.get()
        if x == k or y == k:
            print(d)
            return
        t = min(x, m - y)     # lượng rót bình n -> bình m
        s = min(y, n - x)     # lượng rót bình m -> bình n
        for v in [(n, y), (x, m), (0, y), (x, 0), (x - t, y + t), (x + s, y - s)]:
            if v not in out:
                out.add(v)
                Q.put((v[0], v[1], d + 1))
    print("Khong dong duoc nuoc")

if __name__ == '__main__':
    Q = queue.Queue()
    n, m, k = map(int, input().split())
    BFS(n, m, k, Q)