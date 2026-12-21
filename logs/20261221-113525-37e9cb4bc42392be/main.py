n=int(input())
list=[]
for i in range(1,n+1):
  dem=1
  while i!=1:
    if i%2==0:
      i=i/2
      dem+=1
    else:
      i=(3*i+1)
      dem+=1
  list.append(dem)
print(list.index(max(list))+1, max(list))
      

