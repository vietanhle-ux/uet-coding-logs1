a=float(input())
b=float(input())
c=float(input())

if a!=0  :
  denta=b**2-4*a*c
  if denta>0:
    x1=(-b-denta**0.5)/(2*a)
    x2=(-b+denta**0.5)/(2*a)
    print(f'Nghiem x1 = {x1:.2f}, x2 = {x2:.2f} ')
  elif denta==0:
    print(f'Nghiem kep x = {-b/(2*a):.2f}')
  elif denta<0:
    print('Vo nghiem')
else:
  if b==0 and c!=0:
    print('Vo nghiem')
  elif b!=0 and c!=0:
    print(f'Nghiem x = {-c/b:.2f} ')
  elif b==0 and c==0:
    print('Vo so nghiem')
