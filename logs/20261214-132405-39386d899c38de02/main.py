n=int(input())
dictt={}
for i in range(n):
  key,value=input().split()
  value=int(value)
  dictt[key]=value
nguyen=int(input())
for keys,values in dictt.items():
  if values>nguyen:
    print(keys,values)
  else:
    print('EMPTY')
  

  
