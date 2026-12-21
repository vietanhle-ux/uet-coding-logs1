a=float(input())
b=float(input())
c=float(input())
if a ==0 and b==0 and c!=0:
  print('Vo nghiem')
if a!=0:
  denta=b**2-4*a*c
  if denta==0:
    ngiem1=-b/(2*a)
    print(f'Ngiem x = {ngiem1:.2f}')
