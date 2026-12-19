a=float(input())
b=float(input())
c=float(input())
if a!=0:
  if b**2-4*a*c > 0 and a!= 0:
     x1=(-b+((b**2-4*a*c)**0.5))/(2*a)
     x2=(-b-((b**2-4*a*c)**0.5))/(2*a)
     print(f'Nghiem x1 = {x2:.2f}, x2 = {x1:.2f}')
  elif b**2-4*a*c == 0 and a!= 0:
     x3=-b/(2*a)
     print(f'Nghiem kep x = {x3:.2f} ')
  elif b**2-4*a*c < 0 :
    print('Vo nghiem')
elif a==0 and b != 0 :
  print(f'Nghiem x = {-c/b:.2f}')
elif a==0 and b == 0 and c == 0:
  print('Vo so nghiem')
else:
  print('Vo nghiem')
  