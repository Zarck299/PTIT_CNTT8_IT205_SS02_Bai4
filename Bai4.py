# Phần 1:
# Input
# Biến	        Kiểu dữ liệu	Điều kiện
# age	            int	           < 75
# blood_pressure	int	        90 - 140
# blood_sugar	    int	           < 150

# Output
# "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# "TỪ CHỐI PHẪU THUẬT"
# "Dữ liệu nhập vào không hợp lệ"

# Giải pháp 1 — Gộp điều kiện
# Giải pháp 2 — Điều kiện lồng nhau

# Bảng so sánh
# Tiêu chí	        Flat Logic	        Nested If
# Độ ngắn gọn	        Cao	                Thấp
# Dễ đọc	            Dễ	        Khó hơn do thụt lề
# Thông báo chi tiết	Không	            Có
# Giá trị y khoa	    Thấp	            Cao
# Dễ mở rộng	       Trung bình	        Tốt

# Phần 2:
print("=== SURGERY SCREENING SYSTEM ===")
age = int(input("Enter age: "))
blood_pressure = int(input("Enter systolic blood pressure: "))
blood_sugar = int(input("Enter blood sugar: "))
if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    if age >= 75:
        print("TỪ CHỐI PHẪU THUẬT - Tuổi không đạt")
    elif blood_pressure < 90 or blood_pressure > 140:
        print("TỪ CHỐI PHẪU THUẬT - Huyết áp không đạt")
    elif blood_sugar >= 150:
        print("TỪ CHỐI PHẪU THUẬT - Đường huyết không đạt")
    else:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")