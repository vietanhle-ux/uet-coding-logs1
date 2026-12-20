def max_k_digits(num, k):
  drop = len(num) - k
  stack = []
  for digit in num:
    while drop > 0 and stack and stack[-1] < digit:
      stack.pop()
      drop -= 1
    stack.append(digit)
  return "".join(stack[:k])


num = input().strip()
k = int(input())
print(max_k_digits(num, k))
