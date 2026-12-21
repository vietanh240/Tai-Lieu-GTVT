n = int(input())
a = list(map(int, input().split()))

left = [-1] * n            # chỉ số người cao hơn gần nhất bên trái
st = []
for i in range(n):
    while st and a[st[-1]] <= a[i]:
        st.pop()
    if st:
        left[i] = st[-1]
    st.append(i)

right = [-1] * n           # chỉ số người cao hơn gần nhất bên phải
st = []
for i in range(n - 1, -1, -1):
    while st and a[st[-1]] <= a[i]:
        st.pop()
    if st:
        right[i] = st[-1]
    st.append(i)

res = []
for i in range(n):
    L, R = left[i], right[i]
    if L == -1:
        res.append(R)
    elif R == -1:
        res.append(L)
    elif i - L <= R - i:    # bằng nhau thì lấy chỉ số bé hơn (bên trái)
        res.append(L)
    else:
        res.append(R)
print(*res)                                                     