number=map(int,input().split())
n=list(dict.fromkeys(number))
k=0
m=[]
for i in n :
  k+=i
  m.append(k)
print(m)
  
  