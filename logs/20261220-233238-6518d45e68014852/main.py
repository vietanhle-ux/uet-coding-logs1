def custom_sort(arr):
  chan = []
  le = []

  for x in arr:
    if x % 2 == 0:
      chan.append(x)
    else:
      le.append(x)

  chan.sort()
  le.sort(reverse=True)
  return chan + le

arr = list(map(int, input().split()))
print(custom_sort(arr))
