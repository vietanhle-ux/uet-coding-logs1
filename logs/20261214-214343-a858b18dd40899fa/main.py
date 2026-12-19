def process_scores(data):
  
  dem=0
  list=[]
  for i in range(len(data)):
    dem+=data[i][2]
  tb=dem/len(data)
  list.append(tb:.2f)
  for k in range(len(data)):
    if data[k][2]>tb:
      list.append(data[k][1])
 tup=tuple(list)  
  return(tup)
data = eval(input())
print(process_scores(data))