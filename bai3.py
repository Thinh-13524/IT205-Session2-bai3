# Phân tích và thiết kế giải pháp
# Input
# patient_name: Họ tên bệnh nhân (chuỗi)
# age: Tuổi bệnh nhân (số nguyên)
# Output
# Nếu dữ liệu sai:
# LỖI: Tên không hợp lệ hoặc tuổi không hợp lệ
# Nếu hợp lệ: In phiếu khám gồm:
# Tên
# Tuổi
# Kết quả phân luồng
# Giải pháp
# Dùng if-elif-else để:
# Bước 1: Kiểm tra lỗi
# Tên rỗng hoặc chỉ khoảng trắng -> báo lỗi
# Tuổi < 0 hoặc > 150 -> báo lỗi
# Bước 2: Phân luồng
# < 6 -> Ưu tiên bệnh nhi
# >= 80 -> Ưu tiên người cao tuổi
# còn lại -> khám thường
# Pseudocode
# Nhập tên
# Nhập tuổi
# Nếu tên rỗng hoặc tuổi không hợp lệ:
# In lỗi
# Ngược lại:
# Nếu tuổi < 6: Ưu tiên bệnh nhi
# Elif tuổi >= 80: Ưu tiên người cao tuổi
# Else: Khám thường
# In phiếu khám

patient_name = input("Nhập họ và tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))

if patient_name == "" or age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
elif age < 6 :
    result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif age >= 80:
    result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else :
    result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

print("--- PHIẾU KHÁM BỆNH")
print("tên:",patient_name)
print("Tuổi:",age)
print("Phân luồng", result)
