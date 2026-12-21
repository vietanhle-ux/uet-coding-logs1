a=float(input())
b=float(input())
c=float(input())
if a ==0 and b==0 and c!=0:
  print('Vo nghiem')
if a==0 and b!=0 and c!=0:
  print(f'Nghiem x = {-c/b:.2f} ')
if a!=0 and b!=0 :
  denta=b**2-4*a*c
  x1=(-b-denta**0.5)/(2*a)
  x2=(-b+denta**0.5)/(2*a)
  print(f'Nghiem x1 = {x1:.2f}, x2 = {x2:.2f} ')
