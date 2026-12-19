n=int(input())
dictt={}
for i in range(n):
  key,value=input().split()
  value=int(value)
  dictt[key]=value
for keys,values in dictt.items():
  print(keys,values)
  

  
