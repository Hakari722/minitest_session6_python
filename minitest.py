
# bài 1:
# quantity = int(input("Nhập số lượng tồn kho: "))

# if quantity >= 50:
#     print("Tình trạng: Hàng đầy kho")
# elif quantity >= 10 and quantity < 50:
#     print("Tình trạng: mức an toàn")
# else:
#     print("Tình trạng: sắp hết hàng, cần báo cáo nhập thêm")



# bài 2:
# total = 0
# while True:
#     error_item = int(input("Nhập số lượng hàng lỗi: "))
#     if error_item == -1:
#         break
#     total += error_item
# print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total}")


# bài 3:
ton_kho = 100
while ton_kho > 0:
    export = int(input("Nhập số lượng muốn xuất: "))
    if export < 0:
        print("Không được nhập số âm, vui lòng nhập lại")
        continue
    elif export > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại")
        continue
    else:
        ton_kho -= export
        print("Xuất hàng thành công!")
        print(f"Tồn kho còn lại: {ton_kho}")
        
    if ton_kho == 0:
        print("Kho đã hết hàng")
        break