n=list(map(int,input().split()))
so=int(input())
list=[]
chan=len(n)
for i in range(chan+1):
  for k in range(i+1,chan+1):
    if n[i]+n[k]==so:
      tubo=(n[i], n[k])
      if tubo not in list:
        list.append(tubo)
print(list)

      
