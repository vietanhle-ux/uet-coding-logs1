def is_isomorphic(a: str, b: str) -> bool:
  if len(a)==len(b) and len(set(a))==len(set(b))==len(set(zip(a,b))):
    return True 
  return False

a, b = input().split()
print(is_isomorphic(a, b))