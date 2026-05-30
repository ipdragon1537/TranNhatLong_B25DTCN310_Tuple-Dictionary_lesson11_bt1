# Q1: Tuple product_info ban đầu có bao nhiêu phần tử?
# A1: Tuple product_info ban đầu có tổng cộng 4 phần tử.
# Q2: Phần tử "SP001" đang nằm ở index nào?
# A2: Phần tử "SP001" nằm ở index 0 (phần tử đầu tiên của tuple).
# Q3: Vì sao dòng "product_code = product_info[1]" lấy sai mã sản phẩm?
# A3: Vì trong Python, index bắt đầu từ 0. Việc gọi index 1 sẽ lấy ra phần tử thứ hai là "Áo polo nam" chứ không phải mã sản phẩm "SP001".
# Q4: Phần tử "Áo polo nam" đang nằm ở index nào?
# A4: Phần tử "Áo polo nam" nằm ở index 1.
# Q5: Vì sao dòng "product_name = product_info[2]" lấy sai tên sản phẩm?
# A5: Vì index 2 trỏ đến phần tử thứ ba trong tuple, tức là giá trị "Size L" chứ không phải tên sản phẩm.
# Q6: Vì sao dòng "product_length = product_info.length()" gây lỗi?
# A6: Vì tuple trong Python không có phương thức (method) nào tên là .length(). Do đó hệ thống sẽ báo lỗi dữ liệu `AttributeError`.
# Q7: Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
# A7: Cần dùng hàm xây dựng sẵn (built-in function) là `len(tuple_name)`.
# Q8: Vì sao dòng "product_info[3] = 279000" không hợp lệ? Tuple có cho phép sửa trực tiếp không?
# A8: Dòng này không hợp lệ vì tuple là kiểu dữ liệu bất biến (immutable). Tuple tuyệt đối KHÔNG cho phép sửa đổi, thêm hoặc xóa trực tiếp bất kỳ phần tử nào sau khi tạo.
# Q9: Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
# A9: Cần phải tạo ra một tuple hoàn toàn mới bằng cách cắt các phần tử cũ không đổi kết hợp với giá trị mới, hoặc chuyển tuple sang dạng list để sửa rồi ép kiểu ngược lại.
# Cách sửa
# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
product_info = product_info[:3] + (279000,)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)