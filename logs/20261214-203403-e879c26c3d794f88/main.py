a,b,c=map(int,input().split())
if a>0 and b>0 and c>0:
  if a+b>c and a+c>b and b+c>a :
    if a==b==c:
      print('Tam giac deu')
    elif a==b or b==c or a==c:
      print('Tam giac can')
    else:
      print('Tam giac thuong')
  else:
    print('Khong phai tam giac')
else:
  print('Khong phai tam giac')