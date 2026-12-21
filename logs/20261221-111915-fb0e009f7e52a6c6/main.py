x,y=map(int,input().split())
for i in range(1,x):
  if i*2+(x-i)*4==y:
    print(i,x-i)
    break
else:
    print('invalid')
   