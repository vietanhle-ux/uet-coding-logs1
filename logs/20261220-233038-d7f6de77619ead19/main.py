def max_k_digits(num, k):
  ans = ""
  start = 0
  n = len(num)

  for i in range(k):
    end = n - (k - i) + 1
    best_digit = max(num[start:end])
    ans += best_digit
    start = num.index(best_digit, start, end) + 1

  return ans

num = input().strip()
k = int(input())
print(max_k_digits(num, k))
