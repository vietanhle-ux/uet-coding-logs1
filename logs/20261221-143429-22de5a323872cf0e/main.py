n,k=map(int,input().split())
for i in range(0,k+1):
  if n==3*i-k:
    print("YES")
    break
  else:
    print('NO')
    

