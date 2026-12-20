n = int(input())
khach_moi = []

for i in range(n):
  ten = input().strip()
  khach_moi.append(ten)

for i in range(n):
  if khach_moi[i] == "Nemo":
    if i == 0:
      nguoi_truoc = khach_moi[n - 1]
    else:
      nguoi_truoc = khach_moi[i - 1]

    if i == n - 1:
      nguoi_sau = khach_moi[0]
    else:
      nguoi_sau = khach_moi[i + 1]

    print(f"{nguoi_truoc} and {nguoi_sau}")
    break

