n=int(input())
dictt={}
dicttnew={}
for i in range(n):
  key,value=input().split()
  value=int(value)
  dictt[key]=value
nguyen=int(input())
for keys,values in sorted(dictt.items()):
    if values>nguyen:
      dicttnew[keys]=values
if not dicttnew:
  print('EMPTY')
else:
  for ke,va in dicttnew.items():
    print(ke,va)
 

  

  
