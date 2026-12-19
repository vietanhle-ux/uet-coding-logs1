a,b,c=map(int,input().split())
if a+b>c or a+c>b or b+c>a and a,b,c>0:
  if a==b==c:
    print('Tam giac deu')
  elif a==b or b==c or a==c:
    print('Tam giac can')
  else:
    print('Tam giac thuong')
else:
  print('Khong phai tam giac')