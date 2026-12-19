# Nhập số thực từ bàn phím
x = float(input())

# Tách phần nguyên (cắt bỏ phần thập phân) và phần lẻ
phan_nguyen = int(x)
phan_le = x - phan_nguyen

# 1. Làm tròn lên (ceil)
if phan_le > 0:
    tron_len = phan_nguyen + 1
else:
    tron_len = phan_nguyen

# 2. Làm tròn xuống (floor)
if phan_le < 0:
    tron_xuong = phan_nguyen - 1
else:
    tron_xuong = phan_nguyen

# 3. Làm tròn tới số nguyên gần nhất
if x >= 0:
    if phan_le >= 0.5:
        gan_nhat = phan_nguyen + 1
    else:
        gan_nhat = phan_nguyen
else:
    if phan_le <= -0.5:
        gan_nhat = phan_nguyen - 1
    else:
        gan_nhat = phan_nguyen

# In 3 kết quả trên cùng một dòng, cách nhau bởi dấu cách
print(tron_len, tron_xuong, gan_nhat)