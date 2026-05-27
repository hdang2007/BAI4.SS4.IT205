ma_so_bi_an = 29
so_luot_doan = 0

while so_luot_doan < 10:
    so_luot_doan += 1
    doan = int(input("Nhập số may mắn:"))
    if doan == ma_so_bi_an:
        print ("Chúc mừng! Bạn đã đoán chính xác!")
        break;
    elif doan < ma_so_bi_an:
        print ("Số của bạn nhỏ hơn mã số may mắn!")
    else:
        print( "Số của bạn lớn hơn mã số may mắn!")

if doan != ma_so_bi_an:
    print ("Bạn đã hết lượt. Chúc may mắn lần sau!")