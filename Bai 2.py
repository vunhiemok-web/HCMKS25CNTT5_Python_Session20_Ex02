# # =====================================================
# # PHÂN TÍCH LỖI (CODE REVIEW) - HỆ THỐNG TÍNH THƯỞNG RP
# # =====================================================

# # Câu 1:
# # Giải thích chi tiết lỗi IndexError: tuple index out of range ở dòng r = p[2]

# """
# Lý do:
# - Với "Levi": Tuple có đúng 3 phần tử ("Levi", 120, 2500) 
#   → p[0], p[1], p[2] đều tồn tại → code chạy bình thường.
  
# - Với "SofM": Tuple chỉ có 2 phần tử ("SofM", 150) 
#   → Khi chạy đến dòng r = p[2] thì index 2 vượt quá độ dài tuple (chỉ có index 0 và 1).
#   → Python ném ra lỗi IndexError: tuple index out of range.

# Vì không có xử lý ngoại lệ (try-except), chương trình dừng hoàn toàn ngay tại tuyển thủ SofM, 
# các tuyển thủ sau không được xử lý.
# """

# # Câu 2:
# # Nếu sửa SofM thành ("SofM", 150, 2800), khi đến Optimus sẽ sập ở dòng nào? Lỗi gì?

# """
# Khi đến Optimus ("Optimus", 100, "N/A"):
# - Code sẽ chạy đến dòng: b = (m * 10) + (int(r) * 0.5)
# - int("N/A") không thể chuyển đổi chuỗi "N/A" thành số.
# → Lỗi: ValueError: invalid literal for int() with base 10: 'N/A'

# Chương trình sẽ crash tại dòng tính toán bonus.
# """

# # Câu 3:
# # Lợi ích của việc thêm print("Đang xử lý:", p) ngay dưới dòng for p in ds:

# """
# Lợi ích Debug:
# - In ra thông tin tuple đang được xử lý trước khi lỗi xảy ra.
# - Giúp lập trình viên nhanh chóng xác định chính xác tuyển thủ nào gây lỗi 
#   (ví dụ: thấy ("SofM", 150) in ra ngay trước IndexError).
# - Rất hữu ích khi dữ liệu lớn, không phải đoán mò.
# """

# # Câu 4:
# # Đánh giá tên biến và gợi ý theo Clean Code

# """
# Đánh giá: 
# Cách đặt tên hiện tại rất kém (khó đọc, không tự giải thích), vi phạm Clean Code.

# Gợi ý tên biến tốt:

# - ds     → player_bonus_data hoặc bonus_records
# - p      → player
# - t      → name
# - m      → matches_played
# - r      → mmr
# - b      → bonus_rp
# """

# # =====================================================
# # KẾT LUẬN & KHUYẾN NGHỊ
# # =====================================================
# """
# Hệ thống hiện tại rất dễ crash do:
# - Không kiểm tra độ dài tuple
# - Không xử lý ngoại lệ (ValueError, IndexError)
# - Không có debug log
# - Đặt tên biến kém

# Cần refactor ngay để hệ thống ổn định khi trao thưởng cuối mùa.
# """


# Dữ liệu từ API: (Tên, Số trận, MMR)
data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Thiếu MMR
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: MMR là chữ
]


def calculate_bonus(matches, mmr):
    """Tính thưởng RP: (Số trận * 10) + (MMR * 0.5)"""
    try:
        m = int(matches)
        r = int(mmr)
        total = (m * 10) + (r * 0.5)
        return total
    except:
        return -1   # Lỗi dữ liệu


# ====================== CHẠY HỆ THỐNG ======================
print("--- BẢNG TÍNH THƯỞNG RP ---")

for player_info in data:
    try:
        # Xử lý linh hoạt khi tuple thiếu phần tử
        if len(player_info) == 2:
            name = player_info[0]
            matches = player_info[1]
            mmr = None
        else:
            name = player_info[0]
            matches = player_info[1]
            mmr = player_info[2]
        
        total = calculate_bonus(matches, mmr)
        
        if total == -1:
            if mmr is None:
                print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            else:
                print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
        else:
            print(f"Tuyển thủ {name} nhận được {total} RP")
            
    except:
        print(f"Tuyển thủ {name}: Lỗi không xác định!")

print("--- HOÀN TẤT ---")