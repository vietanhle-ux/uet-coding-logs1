# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
def prime(x):
  if(x<2):
    return False
  for i in range(2,int(x**0.5)+1,1):
    if x%i==0:
      return False
  return True
x=-1
while(x<=0):
  x=int(input())
  if x>0:
    print(prime(x))