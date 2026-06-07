# PHÂN TÍCH LỖI

# Câu 1:
# Trong lời gọi hàm:
# calculate_final_price(100000, 15000, 0.1)
#
# Theo định nghĩa:
# def calculate_final_price(price, discount, shipping_fee)
#
# => 100000 được gán cho price
# => 15000 được gán cho discount
# => 0.1 được gán cho shipping_fee
# ----------------------------------------------------------

# Câu 2:
# Công thức tính:
#
# total = price - (price * discount) + shipping_fee
#
# Sau khi gán sai:
#
# total = 100000 - (100000 * 15000) + 0.1
#
# => total = 100000 - 1500000000 + 0.1
#
# => total = -1499999999.9
#
# Vì discount đáng lẽ phải là 0.1 (10%)
# nhưng lại truyền thành 15000.
# ----------------------------------------------------------

# Câu 3:
# Dòng:
#
# final_payment = order_total + 5000
#
# gây lỗi vì:
#
# order_total đang có giá trị None
#
# Python không thể cộng:
#
# None + int
#
# nên gây ra:
#
# TypeError
# ----------------------------------------------------------

# Câu 4:
# Biến order_total nhận giá trị None vì:
#
# Hàm calculate_final_price()
# chỉ dùng print()
# nhưng không dùng return
#
# Trong Python:
# Nếu hàm không có return
# => mặc định trả về None
# ----------------------------------------------------------

# Câu 5:
# print(total)
#
# - Chỉ in dữ liệu ra màn hình
# - Không trả kết quả cho nơi gọi hàm
#
# return total
#
# - Trả kết quả về cho biến nhận
# - Có thể tiếp tục tính toán sau đó
# ----------------------------------------------------------

# Câu 6:
# Cần sửa:
#
# - Truyền đúng thứ tự tham số:
#   calculate_final_price(100000, 0.1, 15000)
#
# - Thay print(total) bằng:
#   return total
#
# để biến order_total nhận được giá trị tính toán.


# TRIỂN KHAI CODE - Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

# Gọi hàm đúng thứ tự tham số
order_total = calculate_final_price(100000, 0.1, 15000)

# Cộng thêm phí đóng gói
final_payment = order_total + 5000

# Hiển thị kết quả
print("Khách hàng cần thanh toán:", final_payment)