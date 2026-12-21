def decode(s):
    st = [""]   # ngăn xếp lưu xâu tích lũy ở từng tầng ngoặc
    num = 0     # lưu số lần lặp k (hỗ trợ cả k có nhiều chữ số)

    for c in s:
        if c.isdigit():
            num = num * 10 + int(c)
        elif c == "[":
            st.append(str(num))  # lưu tạm hệ số lặp k ngay trước tầng xâu bên trong
            st.append("")        # mở tầng xâu mới
            num = 0
        elif c == "]":
            cur = st.pop()       # xâu bên trong ngoặc vuông
            k = int(st.pop())    # lấy lại số lần lặp k
            st[-1] += cur * k    # nhân k lần rồi cộng dồn vào tầng ngoài
        else:
            st[-1] += c          # ký tự thường thì nối trực tiếp vào tầng hiện tại

    return st[0]


s = input().strip()
print(decode(s))