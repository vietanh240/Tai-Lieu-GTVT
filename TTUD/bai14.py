n, h = map(int, input().split())
a = list(map(int, input().split()))

left = 1
right = max(a)
while left < right:
    mid = (left + right) // 2
    gio = 0
    for x in a:
        gio += (x + mid - 1) // mid
    if gio <= h:
        right = mid
    else:
        left = mid + 1

print(left)