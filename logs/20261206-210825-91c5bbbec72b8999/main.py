def uses_only(word, available):
  return set(word.lower()).issubset(set(available.lower()))


def uses_all(word, required):
  return set(required.lower()).issubset(set(word.lower()))


# Đọc dữ liệu đầu vào
word = input().strip()
letters = input().strip()

# In kết quả
print(uses_only(word, letters))
print(uses_all(word, letters))
