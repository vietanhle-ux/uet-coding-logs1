n=list(map(int,input().split()))
if n==set(n):
  print('Tang')
elif n[::-1]==set(n):
  print('Giam')
else:
  print('Vo danh')
