n=int(input())
dictt={}
for i in range(n):
  key,value=input().split()
  value=int(value)
  dictt[key]=value
nguyen=int(input())
dem=0
for keys,values in sorted(dictt.items()):
  if values>nguyen:
    dem=1
    print(keys,values)
if dem==0:
  print('EMPTY')

  

  
