# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
n=int(input())
while n<=0:
  n=int(input())
  for i in range(2,n):
    if n%i==0:
      print('False')
      break
  print('True')