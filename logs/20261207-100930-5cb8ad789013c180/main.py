so=input().split()
results={}
for i in range(0,len(so),2):
  key=so[i]
  value=so[i+1]
  results[value]=key
print(results)
  
  
