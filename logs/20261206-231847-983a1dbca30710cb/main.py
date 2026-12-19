number=list(map(int,input().split()))
so=int(input())
nnn=[]
for k in number[so::]:
  nnn.append(k)
for i in number[0:so:]:
  nnn.append(i)
haha=tuple(nnn)
print(haha)


 
