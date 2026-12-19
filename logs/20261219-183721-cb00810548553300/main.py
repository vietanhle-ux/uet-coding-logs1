x=float(input())
dem=0
dem1=0
dem2=0
if x<0:
  dem+=int(x-0.5)
  dem1+=int(x)
  if int(x-0.5)!=int(x):
    dem2+=int(x-0.5)
  else:
    dem2+=int(x)
else:
  dem+=int(x+1)
  dem1+=int(x)
  if int(x+0.5)!=int(x):
    dem2+=int(x+0.5)
  else:
    dem2+=int(x)
print(dem,dem1,dem2)
    
    