n=int(input())
if n<0:
  n=-n
dem=1
while n//10 >0:
  dem+=1
  n=n//10
print(dem)
  
  

  

