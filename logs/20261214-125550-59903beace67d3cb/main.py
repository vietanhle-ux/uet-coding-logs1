k=int(input())
number=list(input().split())
dict={}
for i in range(0,len(number),2):
  key=number[i]
  value=int(number[i+1])
  dict[key]=value
newdict={}
for key,value in dict.items():
  if value>k:
    newdict[key]=value
print(newdict)
  
