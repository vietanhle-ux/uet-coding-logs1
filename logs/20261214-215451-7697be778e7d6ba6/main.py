def process_scores(data):
  
  dem=0
  list1=[]
  list2=[]
  if len(data)>0:
    for i in range(len(data)):
      dem+=data[i][1]
    tb=dem/len(data)
    list1.append(tb)
    for k in range(len(data)):
      if data[k][1]>=tb:
        list2.append(data[k][0])
    list1.append(list2)
    tup=tuple(list1)
    return(tup.sort())
  else:
    return(0.0, [])
data = eval(input())
print(process_scores(data))