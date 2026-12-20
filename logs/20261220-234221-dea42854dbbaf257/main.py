n = int(input())
arr = list(map(int, input().split()))

vi_tri = []
for i in range(n - 1, -1, -1):
  if arr[i] == 7:
    vi_tri.append(i)

if len(vi_tri) == 0 or n:
  print("Not found")
else:
  print(*vi_tri)
