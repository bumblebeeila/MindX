# Bài 1
a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: " ))

print("Tổng:", a + b)
print("Hiệu:", a - b)
print("Tích:", a * b)
print("Thương:", a / b)

# Bài 2
l = int(input("Nhập chiều dài: "))
w = int(input("Nhập chiều rộng: "))

print("Chu vi:", (l + w) * 2)
print("Diện tích:", l * w)

# Bài 3
tuoi = int(input("Nhập tuổi của bạn: "))

if tuoi >= 18:
    print("Bạn đã đủ tuổi")
else:
    print("Bạn chưa đủ tuổi")

# Bài 4
diem = int(input("Nhập điểm của bạn: "))

if diem >= 8:
    print("Học sinh giỏi")
elif diem >= 6.5:
    print("Học sinh khá")
elif diem >= 5:
    print("Học sinh trung bình")
else:
    print("Cần cố gắng")

# Bài 5
password = input("Nhập mật khẩu: ")

if password == "python123":
    print("Đăng nhập thành công")
else:
    print("Sai mật khẩu")

# Bài 6
temp = int(input("Nhập nhiệt độ: "))

if temp >= 35:
    print("Trời rất nóng")
elif temp >= 28:
    print("Trời nóng")
elif temp >= 20:
    print("Thời tiết bình thường")
else:
    print("Trời lạnh")

# Bài 7
money = int(input("Nhập số tiền của bạn: "))

if money >= 500000:
    discount = 0.2
elif money >= 200000:
    discount = 0.1
else:
    discount = 0

print("Tiền ban đầu:", money)
print("Giảm giá: ", f"{discount * 100:.0f}", "%", sep = "")
print("Tiền cuối cùng:", f"{money * (1 - discount):.0f}")

# Bài 8
num = int(input("Nhập một số nguyên: "))

if (num % 2):
    print("Số lẻ")
else:
    print("Số chẵn")

# Bài 9
# -------------------------------------------
# Đoạn code sẽ in ra "B", vì x = 7 mà 7 < 10.
# -------------------------------------------

# Bài 10



#                                 -------------------------
#                               /                       /
#                              /      NHẬP ĐIỂM        /
#                             /                       /
#                            /      HỌC SINH         /
#                           /                       /
#                          ------------------------
#                                     |   |
#                                     |   |
#                                   __|   |__
#                                   \       /
#                                    \     /
#                                     \   /
#                                      \ /
#                                       V
#                                      ***
#                                   ***   ***
#              (KHÔNG)           ***         ***              (CÓ)
#              ~~~~~~~~~~~~~~~~***              ***~~~~~~~~~~~~~~~
#             |             ***    Điểm > 5 ?     ***             |
#             |    |~~~~~~~~~~***               ***~~~~~~~~~~|    |
#             |    |             ***         ***             |    |
#           \       /               ***   ***              \       /
#            \     /                   ***                  \     /
#             \   /                                          \   /
#              \ /                                            \ /
#               V                                              V
#     --------/-------------                         ----------------------
#    /  __   __ ,_____    /                         /  __    /\           /
#   /  | _) /  \   |     /                         / _|_ \  /_\  |   |   /
#  /   |  \ \__/   |    /                         /   |__/ /   \ \__ /  /
# /                    /                         /           O         /
# ---------------------                          ---------------------