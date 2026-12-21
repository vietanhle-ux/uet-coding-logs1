# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
while n<=0:
  n=int(input())
for i in range(2,n):
  if n%i==0:
    print('False')
      break
print('True')