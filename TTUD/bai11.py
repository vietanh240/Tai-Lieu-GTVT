n = int(input())
a = list(map(int, input().split()))

# Tìm vị trí i từ phải sang trái sao cho a[i] < a[i + 1]
i = n - 2
while i >= 0 and a[i] >= a[i + 1]:
    i -= 1

if i >= 0:
    # Tìm phần tử đầu tiên từ phải sang lớn hơn a[i] để đổi chỗ
    j = n - 1
    while a[j] <= a[i]:
        j -= 1
    a[i], a[j] = a[j], a[i]

# Đảo đoạn từ i + 1 đến hết mảng (nếu i == -1 thì đảo cả mảng thành tăng dần)
l, r = i + 1, n - 1
while l < r:
    a[l], a[r] = a[r], a[l]
    l += 1
    r -= 1

print(*a)