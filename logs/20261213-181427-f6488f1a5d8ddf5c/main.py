# Write your code here
n=list(map(int,input().split()))
haha={
  'positives':'',
  'negatives':'',
  'zeros':''
}
dem=0
dem2=0
dem3=0
for i in n:
  if i >0:
    dem +=1
  elif i<0:
    dem2+=1
  else:
    dem3+=1
haha['positives']=dem
haha['negatives']=dem2
haha['zeros']=dem3
print(haha)