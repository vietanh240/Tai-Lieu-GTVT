#Duy tri cua so [left,i] ko co phan tu trung
#Dung tu dien last[x] de luu vi tri gan nhat cua x
#Xet A[i]=x neu x da co va last[X]>=left thi left =last[x]+1. Sau do gan last[x]=i va cap nhat best=
#con tro left chi tien nen do phuc tap o(n)
n=int(input())
a = list(map(int,input().split()))

last = {}
left = 0
best = 0
for i,x in enumerate(a):
    if x in last and last[x] >=left:
        left = last[x] + 1
    last[x]=i
    best=max(best,i-left+1)
    
print(best)

