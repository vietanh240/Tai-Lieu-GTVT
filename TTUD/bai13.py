#Duy tri cua so truot left co toi da 2 loai qua
#Su dung tu dien last de luu vi tri gan nhat cua loai qua x
#Neu len(last)>2 -> trong last co  nhieu hon 2 loai qua nen ta loai bo qua co last min va cap nhat left = last[loại bỏ] + 1 sau do xoa loai bo khoi last
#Cap nhat best bang best=max(best, i - left + 1)
#Vi con tro left i chi tien nen do phuc tạp on
n = int(input())
a = list(map(int, input().split()))

last = {}
left = 0
best = 0

for i, x in enumerate(a):
    last[x] = i

    if len(last) > 2:
        loai_bo = min(last, key=last.get)
        left = last[loai_bo] + 1
        last.pop(loai_bo)

    best = max(best, i - left + 1)

print(best)