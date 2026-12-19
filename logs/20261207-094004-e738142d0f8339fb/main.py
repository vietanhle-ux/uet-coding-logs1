# Write your code here
number=list(map(int,input().split()))
list=[]
list2=[]
list2=[]
for i in number:
  haha=number.count(i)
  list.append(haha)
for k in range(len(list)):
  if list[k]==max(list):
    list2.append(list[k])
for m in list2:
  print(min(number[m]))
  

  

