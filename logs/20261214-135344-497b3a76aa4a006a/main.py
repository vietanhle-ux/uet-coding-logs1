name=input()
sinh_nhat=input().split('-')
year=int(input())
if year-sinh_nhat[2]<0:
  print(f'Calculated age is negative({year})!')
  