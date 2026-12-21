n=int(input())
f1=0
f2=1
list=[0,1]
while f2<n:
  fmoi=f1+f2
  f1=f2
  f2=fmoi
  list.append(fmoi)
if n in list:
  print(list.index(n)+1)
else:
  print('invalid')
  
