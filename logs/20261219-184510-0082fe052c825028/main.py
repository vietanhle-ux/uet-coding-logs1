x=float(input())
dem=0
dem1=0
dem2=0
if x<0 and int(x)!=x:
  dem+=int(x)
  dem1+=int(x-1)
  if int(x-0.5)!=int(x):
    dem2+=int(x-0.5)
  else:
    dem2+=int(x)
else:
  dem+=int(x+1)
  dem1+=int(x)
  if int(x+0.5)!=int(x):
    dem2+=int(x+0.5)
  elif x>0 and x!=int(x):
    dem2+=int(x)
  elif x==int(x):
    dem=int(x)
    dem1=int(x)
    dem2=int(x)
print(dem,dem1,dem2)
    
    