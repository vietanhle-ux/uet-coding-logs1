so=input().split()
results={}
for items in so :
  key,value=items
  if value not in results:
    results[value]=[]
  results[value].append(key)
print(results)
  
  
