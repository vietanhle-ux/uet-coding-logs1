number=eval(input().split())
number2=eval(input().split())
res=number.copy()
for k,v in number2.items:
  if k in res:
    res[k]+=v
  else:
    res[k]=v
print(dict(sorted(res.items())))
    