n=list(map(int,input().split()))
so=int(input())
list=[]
for i in n:
  for k in n:
    if i!=k and i+k==so:
      list.append(sorted(k, i))
print(sorted(list))
      
