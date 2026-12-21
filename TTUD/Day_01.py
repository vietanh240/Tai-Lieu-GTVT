# 1. Nhập vào từ bàn phím 2 số nguyên a và b. Tính tổng 2 số nguyên đó
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# print("Tồng hai số là: ", num1 + num2)

# 2. Bài 1.3. Tính bình phương của 1 số nguyên
# a = int(input("Nhập a: "))
# print(f"Bình phương của {a} là: ", a**2)

# 3. Nhập vào từ bàn phím 2 số nguyên a và b. Tính thương của 2 số nguyên đó
# a = int(input("Nhập a: "))
# b = int(input("Nhập b: "))
# thuong = a/b
# print("Thương của 2 số đó là %.2f" % thuong)
# print(f"Thương của 2 số là {thuong:.2f}")

# 4. Nhập vào từ bàn phím số nguyên dương n. Hãy tính tổng dãy số 1 + 2 + 3 + ... + n
# n = int(input("Nhập n: "))
# sum = 0
# for i in range(n+1):
#     sum+=i
#
# print(f"Tổng của {n} số nguyên dương là: ", sum)

# 5. Nhập vào 2 số nguyên và in ra tổng, hiệu, tích, thương ( lấy độ chính xác với 2 chữ số).
# a = int(input("Nhập a: "))
# b = int(input("Nhập b: "))
# tong = a+b
# hieu = a - b
# tich = a * b
# thuong = a / b
#
# print(tong, hieu, tich, f"{thuong:.2f}")

# 6. Tính và in ra phần nguyên và phần dư của phép chia 2 số nguyên a, b
# a, b = map( int, input("Nhập a, b: ").split())
# phan_Nguyen = a//b
# phan_Du = a%b
# print(phan_Nguyen, phan_Du)

# 7. Chuyển đơn vị đo C và F. Công thức chuyển đơn vị đo nhiệt độ từ C sang F như sau: F = (C * 9 / 5) + 32.
# C = int(input("Nhap độ C: "))
# F = (C*9/5)+32
# print(f"{C} độ C = {F:.2f} độ F ")

# 8. Cho 2 số nguyên dương a và b. Tìm số chia hết cho b lớn nhất và phải nhỏ hơn a. Chú ý không dùng vòng lặp và các hàm có sẵn.
# a = int(input("Nhập a: "))
# b = int(input("Nhập b: "))
# x = (a - 1) // b * b
# print(x)

# 9. Cho 2 số nguyên dương a và b. Tìm số chia hết cho b nhỏ nhất và lớn hơn hoặc bằng a. Chú ý không dùng vòng lặp và các hàm có sẵn.
# a, b = map(int, input("Nhập a và b: ").split())
# x = (a+b-1)//b*b
# print(x)

# 10. Kiểm tra 1 số đầu vào có phải là số chia hết cho cả 3 và 5 hay không
# n = int(input("Nhập số cần kiểm tra: "))
# if n % 3 == 0 | n % 5 == 0 :
#     print(1)
# else:
#     print(0)

# 11. Năm nhuận là năm chia hết cho 400 hoặc ( chia hết cho 4 và không chia hết cho 100).
# n = int(input("Nhập năm cần kiểm tra: "))
# if n <= 0:
#     print("INVALID")
# elif n % 400 == 0 or ( n % 4 == 0 and n % 100 !=0 ):
#     print("YES")
# else:
#     print("NO")

# 12. Nhập vào 1 kí tự duy nhất và kiểm tra xem kí tự đó có phải là chữ cái hay ko
# c = input("Nhập vào 1 chữ cái : ")
# if ('A' <= c <= 'Z') or ('a' <= c <= 'z'):
#     print("YES")
# else:
#     print("NO")

# 13. Nhập vào 1 ký tự và kiểm tra xem đó có phải là 1 chữ số hay ko
# c = input("Nhập vào 1 kí tự : ")
# if '0' <= c <= '9':
#     print("YES")
# else:
#     print("NO")

# 14. Đồng Xu
# a, b, c , n = map(int, input("Nhập: ").split())
# tong = a + b + c + n
# if tong % 3 == 0 and tong // 3 >= max(a, b, c ):
#     print("YES")
# else:
#     print("NO")

# 15. Nhập vào số nguyên n (0<=n<=10^18). Đếm số lượng chữ số của n là số nguyên.
# n = int(input())
# if n == 0:
#     print(1)
# else:
#     dem = 0
#     while n > 0:
#         dem+=1
#         n//=10
#     print(dem)

#
a, b = map(int, input().split())
print(a +b)

