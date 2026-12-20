def binary_search(arr, left, right, target):
  while left <= right:
    # Tính chỉ số ở giữa, tránh tràn số
    mid = left + (right - left) // 2

    # Kiểm tra xem target có nằm ở chính giữa không
    if arr[mid] == target:
      return mid

    # Nếu target lớn hơn, bỏ qua nửa bên trái
    elif arr[mid] < target:
      left = mid + 1

    # Nếu target nhỏ hơn, bỏ qua nửa bên phải
    else:
      right = mid - 1

  return -1

result = binary_search(numbers, 0, len(numbers) - 1, x)
print(result)  # Kết quả: 5
