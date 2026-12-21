import heapq

s = input().strip()
tan_so={}
tong_bit = 0
for c in s:
    tan_so[c] = tan_so.get(c,0)+1
heap = list(tan_so.values())
heapq.heapify(heap)

if (len(heap)==1):
    print(len(s))
else:
    while len(heap)>1:
        x=heapq.heappop(heap)
        y=heapq.heappop(heap)
        tong_bit += x+y
        heapq.heappush(heap,x+y)
    print(tong_bit)
    #Sử dụng heap để lưu tần số của các kí tự, sử dụng từ điển tan_so để lưu số lần xuât hiện của các kí tự
#Nếu chỉ có 1 kí tự -> mỗi kí tự là 1 bit nên in luôn ra kết quả chính là độ dài của xâu
#Nếu có hơn 1 kí tự  thì ta lấy 2 tần số nhỏ nhất trong heap rồi cộng vào tong_bit sau đó gộp vào nút cha mới là x+y
#do mọi kí tự trong 2 nút vừa gộp đều tăng thêm 1 bit nên số bit tăng đúng bằng x+Y
#lặp lại cho tới khi heap có 1 phần tử thì in tong_bit
#Do có tối đa 26 kí tự nên có tối đa 25 lần gộp nên độ phức tạp là O(n+26log26) với n là độ dài xâu