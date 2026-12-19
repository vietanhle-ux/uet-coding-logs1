a,b=map(int,input().split())
dem=0
for i in range(a,b+1):
  for j in range(2,i):
    if i%j==0:
    dem+=i
    else:
      break
      dem+=i
print(dem)