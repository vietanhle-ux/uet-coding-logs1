name=input()
sinh_nhat=input().split('-')
year=int(input())
age=year-int(sinh_nhat[2])
dictt={}
if year-int(sinh_nhat[2])<0:
  print(f'Calculated age is negative ({year-int(sinh_nhat[2])})!')
else:
  dictt['name']=name
  dictt['age']=age
  print(dictt)
  
  
  