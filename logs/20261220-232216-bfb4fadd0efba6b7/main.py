def length_of_lis(nums):
  if not nums:
    return 0
  n = len(nums)
  dp = [1] * n
  for i in range(1, n):
    for j in range(i):
      if nums[i] > nums[j]:
        dp[i] = max(dp[i], dp[j] + 1)
  return max(dp)


raw_input = input().strip()
if raw_input.startswith("[") and raw_input.endswith("]"):
  raw_input = raw_input[1:-1]

if raw_input:
  nums = [int(x.strip()) for x in raw_input.replace(",", " ").split()]
else:
  nums = []

print(length_of_lis(nums))
