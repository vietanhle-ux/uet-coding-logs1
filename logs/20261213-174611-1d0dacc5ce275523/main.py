so=list(map(int,input().split()))
dem={}
for x in so:
  if i in dem:
    dem[x]+=1
  else:
    dem[x]=1
max_=max(dem.value())
ketqua=min(x for x in dem if dem[x]==max_)
print(ketqua)
  