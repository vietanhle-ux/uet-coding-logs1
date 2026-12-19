f0=0
f1=1
f2=f1+f0
n=int(input())
if n==0:
  print(0)
else:
  for i in range(n-1):
    f2=f1+f0
    f0=f1
    f1=f2
  print(f2)