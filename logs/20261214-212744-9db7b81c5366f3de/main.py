# Write your code here
a,b=map(int,input().split())
c=list(map(int,input(),split()))
list=[]
for i in range(0,a-b):
  list.append(min(c[i:i+b:1]))
print(list)


