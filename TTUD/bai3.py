#Xếp hàng (tichpxxephang)
n = int(input())
a = list(map(int, input().split()))[:n]
ans = 0
st = []
for h in a:
    while st and st[-1][0] < h:
        ans += st[-1][1]
        st.pop()
    if st and st[-1][0] == h:
        cnt = st[-1][1]
        ans += cnt
        st.pop()
        if st: 
            ans += 1
        st.append((h, cnt + 1))
    else:
        if st:
            ans += 1
        st.append((h, 1))

print(ans)