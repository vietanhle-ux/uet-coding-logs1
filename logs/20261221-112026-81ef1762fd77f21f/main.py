s=input()
co_hoa=False
co_thuong=False
co_so=False
for ch in s:
  if ch.isupper():
    co_hoa=True 
  elif ch.islower():
    co_thuong=True
  elif ch.isdigit():
    co_so=True
if len(s)>=8 and co_hoa and co_thuong and co_so:
  print('Valid')
else:
  print('Invalid')