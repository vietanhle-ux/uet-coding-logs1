chuoi=input().split()
haha={}
for i in chuoi:
  if i not in haha:
    haha[i]=1
  else:
    haha[i]+=1
print(haha)
    
  