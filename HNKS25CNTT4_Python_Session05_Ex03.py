# input: số lượng phòng, số hàng và số ghế (tất cả đều kiểu int)
# output: sơ đồ phòng học được biểu diễn bằng một hình chữ nhật gồm các dấu * hoặc thông báo lỗi nếu nhập sai

# Đề xuất giải pháp:
# Yêu cầu nhập số lượng phòng trc, ktra số lượng phòng phải > 0, in lỗi và kết thúc chương trình
# Nhập đúng thì mới dùng for duyệt theo số lượng phòng học
# Nhập hàng và ghế, có ktra điều kiện mỗi lần nhập hàng và ghế phải > 0 thì bỏ qua phòng, <= 10 thì dừng chương trình
# rồi tiếp tục dùng for lặp vòng trong theo số hàng, rồi tiếp for lặp trong theo số ghế, nếu đã đúng hết thì in ra sơ đồ

# Luồng, các bước kết hợp code luôn
total_rooms = int(input("Nhập số lượng phòng cần kiểm tra: "))             # yêu cầu nhập số phòng và bắt buộc ép về kiểu int
if total_rooms <= 0:                                          # phòng <= 0 hiện thông báo
    print("Số lượng phòng học không hợp lệ")
else:                                                  # nhập đúng thì bắt đầu vào quá trình vẽ sơ đồ

    for room in range(1, total_rooms + 1):      # dùng vòng for lặp theo số phòng
        print(f"\nSơ đồ phòng {room}")
                
        total_rows = int(input("Nhập số hàng: "))    

        if total_rows <= 0:   # hàng <= 0 hiện thông báo và dùng continue bỏ qua lần nhập
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        elif total_rows > 10:  # hàng > 10 hiện thông báo và dùng break dừng nhập
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        # nhập đúng thì mới cho nhập ghế
        total_seats = int(input("Nhập số ghế: "))

        if total_seats <= 0:   # ghế <= 0 hiện thông báo và bỏ qua lần nhập
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        elif total_seats > 10:  # ghế > 10 hiện thông báo và dừng nhập
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        # kiểm tra qua tất cả các diểu kiện trên thì tiếp tục lồng 2 vòng for để vẽ
        for row in range(total_rows):        # xác định hàng ngang
            for seat in range(total_seats):  # xác định hàng dọc
                print("* ", end="")
            print()   # để xuống dòng