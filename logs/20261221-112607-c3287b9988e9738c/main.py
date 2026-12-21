n,m=map(int,input().split())

uoc=[]
for i in range(1,n):
    if n%i==0:
      uoc.append(i)
uoc2=[]
for k in range(1,m):
    if m%k==0:
      uoc2.append(k)
x=sum(uoc)
v=sum(uoc2)
if x==m and v==n:
  print('true')
else:
  print('false')
