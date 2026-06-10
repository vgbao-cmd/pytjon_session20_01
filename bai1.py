data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

# Hàm xử lý dồn cục, đặt tên biến kém
def tinh_toan(ds):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for x in ds:
        n = x[0]
        kill = x[1]
        deaths = x[2]
        assists = x[3]
        
        # Xử lý lỗi dữ liệu và ép kiểu
        try:
            kill = int(kill)
            deaths = int(deaths) if deaths != "0" else 1  # Tránh chia cho 0
            assists = int(assists)
            kda = (kill + assists) / deaths
            print(f"Tuyển thủ {n} có chỉ số KDA là: {kda:.2f}")
        except ValueError:
            print(f"Tuyển thủ {n} có dữ liệu không hợp lệ.")

# Chạy hệ thống
tinh_toan(data)
'''
Nếu deaths bằng 0, phép chia sẽ không hợp lệ và Python sẽ ném ra một ngoại lệ ZeroDivisionError. Trong mã gốc, trường hợp này không được xử lý, dẫn đến việc chương trình dừng lại với thông báo lỗi
Khi xử lý đến Chovy, chương trình sẽ gặp lỗi ValueError. Nguyên nhân là do giá trị của deaths là "ba", không thể chuyển đổi thành số nguyên. Khi thực hiện int(deaths), Python sẽ ném ra một ngoại lệ ValueError vì không thể ép kiểu chuỗi không phải số thành số nguyên.
kill,deaths,assists
Việc tách công thức tính KDA ra thành một hàm riêng biệt có những lợi ích sau:
Giảm thiểu mã lặp lại,Dễ bảo trì,Tăng tính tái sử dụng,Cải thiện tính rõ ràng
'''