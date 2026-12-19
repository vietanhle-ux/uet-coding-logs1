so=list(map(int,input().split()))
dem={}
for x in so:
  if x in dem:
    dem[x]+=1
  else:
    dem[x]=1
max_=max(dem.values())
ketqua=min(x for x in dem if dem[x]==max_)
print(ketqua)
  