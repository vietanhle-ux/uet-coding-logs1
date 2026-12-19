number=input()
number2=input()
res=number.copy()
for k,v in number2.items():
  if k in res:
    res[k]+=v
  else:
    res[k]=v
print(dict(sorted(res.items())))
    