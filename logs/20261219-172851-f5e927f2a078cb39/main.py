a,b=map(int,input().split())
m=a^b
b=b^m
a=m

print(a,b)
