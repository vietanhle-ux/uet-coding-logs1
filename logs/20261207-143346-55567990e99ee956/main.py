number=eval(map(int,input().split()))
number2=eval(map(int,input().split()))
list=[]
for i,j in zip(len(number),len(number2)):
    if number[i]==number[j]:
      list.append(number[i])
print(list)