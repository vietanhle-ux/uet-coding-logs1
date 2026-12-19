# Nhập số kWh điện tiêu thụ trong tháng
kwh = int(input())

# Tính tiền điện theo từng bậc thang
if kwh <= 50:
    tien_dien = kwh * 1500
elif kwh <= 100:
    tien_dien = 50 * 1500 + (kwh - 50) * 2000
else:
    tien_dien = 50 * 1500 + 50 * 2000 + (kwh - 100) * 3000

# In kết quả số tiền điện phải trả
print(tien_dien)