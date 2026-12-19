n=list(map(int,input().split()))
so=int(input())
list=[]
chan=len(n)
for i in range(chan):
  for k in range(i+1,chan):
    if n[i]+n[k]==so:
      tubo=(n[i], n[k])
      if tubo not in list:
        list.append(tubo)
print(sorted(list))

      
