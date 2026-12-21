# Biểu thức lambda và trình hàm



# f = lambda x:x*x
# g = lambda x,y:x+2*y
# print(f(3), g(3,5))
# gt = lambda  x:1 if x<=1 else gt(x-1)*x
# print(gt(100))
# a = [4,7,2,8,1,6,9,3,5]
# b = list(map(f,a))
# c = list(map(gt,a))
# print(b, c, sep='\n')

# Kiểm tra tính đơn điệu
# hàm map(f,a) -> [f(a0), f[a1],..., f(an-1)]

# if any(list(map(lambda x:x%2==0, a ))) : print("Dãy số có ptử chẵn")
# else: print("Mọi phần tử đều lẻ")

# def ktra(f,a):
#     return all(map(f, list(zip(a,a[1:]))))
#
# if __name__ == '__main__':
#     n = int(input())
#     a = list(map(int,input().split()))
#     if ktra(lambda x:x[0] == x[1], a): print("Dãy bằng nhau")
#     elif ktra(lambda x:x[0] < x[1], a): print("Dãy đơn điệu tăng ngặt ")
#     elif ktra(lambda x:x[0] > x[1], a): print("Dãy đơn điệu giảm ngặt")
#     elif ktra(lambda x:x[0] <= x[1], a): print("Dãy đơn điệu tăng")
#     elif ktra(lambda x:x[0] >= x[1], a): print("Dãy đơn điệu giảm")
#     else: print("Dãy ko đơn điệu ")
#
# # Tính tổng trên dãy số nguyên
# n = int(input())
# a = list(map(int,input().split()))
# print(sum(map(lambda x:x[0]*x[1], zip(range(n,0, -1),a))))

class Diem:
    def __init__(self,_x = 0,_y = 0):
        self.x, self.y = _x, _y
    def __str__(self):
        return "(%.3f, %.3f)"%(self.x,self.y)
    def kc(self, other):
        return ((self.x-other.x)**2 + (self.y-other.y)**2)**0.5
if  __name__ == '__main__':
    A = Diem()
    print(A.x, A.y)
    B = Diem(6)
    C = Diem(4, 5)
    print(B, C)
    print(A.kc(B))


