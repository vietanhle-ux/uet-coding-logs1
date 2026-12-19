# Write your code here
number=list(map(int,input().split()))
list=[]
list2=[]
list3=[]
for i in number:
  haha=number.count(i)
  list.append(haha)
for k in range(len(list)):
  if list[k]==max(list):
    list2.append(k)
for m in list2:
  list3.append(number[m])
print(min(list3))
  

  

