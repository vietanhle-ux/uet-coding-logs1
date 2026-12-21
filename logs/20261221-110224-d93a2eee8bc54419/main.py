n=int(input())
i=2
max_prime=-1
while i*i<=n:
 while n%i ==0:
   max_prime=i
   n//=i
 i+=1
if n>1:
  max_prime=n
print(max_prime)