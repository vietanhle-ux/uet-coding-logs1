def binary_search_left(arr, target):
  left, right = 0, len(arr)
  while left < right:
    mid = (left + right) // 2
    if arr[mid] < target:
      left = mid + 1
    else:
      right = mid
  return left

def min_interval(intervals, queries):
  intervals.sort(key=lambda x: x[1] - x[0] + 1)

  sorted_q = sorted((q, i) for i, q in enumerate(queries))
  q_vals = [q for q, _ in sorted_q]

  ans = [-1] * len(queries)

  for l, r in intervals:
    length = r - l + 1
    idx = binary_search_left(q_vals, l)

    while idx < len(q_vals) and q_vals[idx] <= r:
      orig_idx = sorted_q[idx][1]
      if ans[orig_idx] == -1:
        ans[orig_idx] = length
      idx += 1

  return ans

intervals = eval(input())
queries = eval(input())
print(min_interval(intervals, queries))
