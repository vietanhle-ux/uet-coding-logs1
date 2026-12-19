number=list(map(int,input().split()))
ha=[]
for i in number[::-1]:
  ha.append(i)
kkk=tuple(ha)
print(number[0], number[-1], kkk)