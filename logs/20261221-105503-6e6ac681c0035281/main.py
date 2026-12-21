k=int(input())
while k<=0 :
  k=int(input())
if k==1:
  print('False')
else:  
  for i in range(2,k):
    if k%i==0 :
      print('False')
      break
  else:
      print('True')
     
   