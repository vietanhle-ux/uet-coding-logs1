so=input().split()
results={}
for items in so :
  key,value=items.split(':')
  if key not in results:
    results[key]=[]
    results[key].append(value)
print(results)
  


