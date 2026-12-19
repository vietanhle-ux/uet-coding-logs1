f0=0
f1=1
n=int(input())
for i in range(n):
  f2=f1+f0
  f0=f1
  f1=f2
print(f2)