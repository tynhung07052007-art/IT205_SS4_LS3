# Hệ thống output :
#     Nhập số lượng hóa đơn trong ca: 
#     Nhập giá trị hóa đơn thứ 1: 150000 
#     Nhập giá trị hóa đơn thứ 2: 1200000
#     Nhập giá trị hóa đơn thứ 3: 500000
# KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE 
# Hóa đơn có giá trị cao nhất: 1200000 VND
# Hóa đơn giá trị thấp nhất: 150000 VND
# Hệ thống bắt buộc tui thực hiện 3 chức năng sau:
#     chức năng 1: 
#         Yêu cầu người dùng nhập vào tổng số lượng hóa đơn đã xuất trong ca 
#     chức năng 2:
#         yêu cầu lặp và nhập giá trị cho từng đơn 
#     chức năng 3:
#         tìm ra giá trị hóa đơn lớn nhất là max và hóa đơn nhỏ nhất là min sau khi kết thúc việc đã nhập. 
# Tìm hóa đơn cao nhất và thấp nhất trong ca làm việc

# Nhập số lượng hóa đơn
soLuongHoaDon = int(input("Nhập số lượng hóa đơn trong ca: "))

# Nhập hóa đơn đầu tiên để khởi tạo max và min
giaTri = int(input("Nhập giá trị hóa đơn thứ 1: "))
hoaDonLonNhat = giaTri
hoaDonNhoNhat = giaTri
for i in range(2, soLuongHoaDon + 1):
    giaTri = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    if giaTri > hoaDonLonNhat:
        hoaDonLonNhat = giaTri
    if giaTri < hoaDonNhoNhat:
        hoaDonNhoNhat = giaTri
print("\n--- KẾT QUẢ KIỂM TRA CA RIKKEI STORE ---\n")
print(f"Hóa đơn có giá trị cao nhất: {hoaDonLonNhat} VND")
print(f"Hóa đơn có giá trị thấp nhất: {hoaDonNhoNhat} VND")
