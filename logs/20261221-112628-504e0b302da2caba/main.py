n=int(input())
k=0

while str(n)!=str(n)[::-1]:
  n+=int(str(n)[::-1])
  k+=1
print(k, n)
  