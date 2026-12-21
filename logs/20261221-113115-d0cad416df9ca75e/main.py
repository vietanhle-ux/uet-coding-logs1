n=int(input())
list=[]
for i in range(1,n+1):
  x=i
  dem=1
  while x!=1:
    if x%2==0:
      x=x/2
      dem+=1
    else:
      x=(3*x+1)
      dem+=1
  list.append(dem)
print(list.index(max(list))+1, max(list))
      

