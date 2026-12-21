#Khối lượng hóa chất (tichpxweighthoachat)
W = {'C': 12, 'H': 1, 'O': 16}

def mass(s):
    st = [0]
    last = 0
    for c in s:
        if c in W:
            last = W[c]
            st[-1] += last
        elif c == '(' :
            st.append(0)
        elif c == ')':
            last = st.pop()
            st[-1] += last
        elif c.isdigit():
            st[-1] += last * (int(c) - 1)

    return st[0]

t = int(input())
for _ in range(t):
    print(mass(input().strip()))