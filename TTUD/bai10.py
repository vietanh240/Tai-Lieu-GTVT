import sys
sys.setrecursionlimit(300000)
class Node:
    def __init__(self, a, b):
        self.a, self.b = a, b
        self.elem = b - a
        self.left = self.right = None
def update(H, k):
    if H.left == None:
        H.left, H.right = Node(H.a, k), Node(k, H.b)
    else:
        update(H.left if H.left.b > k else H.right,k)
    H.elem = max(H.left.elem, H.right.elem)
n, m = map(int, input().split())
a = list(map(int, input().split()))
root = Node(0, m)
res = []
for k in a:
    update(root, k)
    res.append(root.elem)
print(*res)


