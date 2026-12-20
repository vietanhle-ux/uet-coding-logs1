def most_frequent_element(arr):
  counts = {}
  for num in arr:
    counts[num] = counts.get(num, 0) + 1

  max_count = 0
  most_frequent = None

  for num in arr:
    if counts[num] > max_count:
      max_count = counts[num]
      most_frequent = num

  return most_frequent, max_count


arr = list(map(int, input().split()))
if arr:
  val, freq = most_frequent_element(arr)
  print(f"{val} xuat hien nhieu nhat, som nhat, {freq} lan")
