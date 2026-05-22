# câu 1
inventory_quantity = int(input("Nhập số lượng tồn kho: "))
if inventory_quantity >= 50:
    print("Tình trạng: Hàng đầy kho")
elif inventory_quantity >= 10 and inventory_quantity < 50:
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng cần báo cáo nhập thêm")

# câu 2
tong_so_hang_loi = 0
while True:
    total_eroll = int(input("Nhập số lượng hàng lỗi: "))

    if total_eroll == -1:
        break
    else:
        tong_so_hang_loi += total_eroll
print(f"Tổng số hàng lỗi thu hồi trong ngày là: {tong_so_hang_loi}")

# câu 3
keyboard = 100
while True:
    so_luong_muon_xuat = int(input("Nhập số lượng muốn xuất: "))
    
    if so_luong_muon_xuat < 0:
        print("Không được nhập số âm, vui lòng nhập lại")
        continue
    elif so_luong_muon_xuat > keyboard:
        print("Kho không đủ hàng, vui lòng nhập lại ")
        continue
    else:
        print("Xuất kho thành công")
        keyboard -= so_luong_muon_xuat
        print(f"Tồn kho còn lại: {keyboard}")
        break
