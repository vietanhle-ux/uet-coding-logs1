n=map(int,input().split())
hihi=[]
haha=[]
for i in n:
  if i%2==0:
    hihi.append(i)
  else:
    haha.append(i)
print(tuple(hihi))
print(tuple(haha))