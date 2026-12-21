def classifyNumber(n):
    uoc=0
  for i in range(1,n):
    if n%i==0:
      uoc+=i
  if n==uoc:
    return 0
  elif uoc<n:
    return -1
  else:
    return 1
    
n = int(input())
print(classifyNumber(n))