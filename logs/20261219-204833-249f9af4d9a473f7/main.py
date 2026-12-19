# Nhập 6 đầu điểm trên cùng một dòng, cách nhau bởi dấu cách
a1, b1, c1, a2, b2, a3 = map(float, input().split())

# Tính điểm trung bình theo công thức
tb = ((a1 + b1 + c1) + (a2 + b2) * 2 + a3 * 3) / 10

# In kết quả lấy đến 1 chữ số phần thập phân
print(f"{tb:.1f}")
