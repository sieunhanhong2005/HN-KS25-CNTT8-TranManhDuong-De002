danh_sach_sp = []

def show_san_pham():
    if not danh_sach_sp:
        print("Danh sach trong")
        return
    print(f"{'Ma SP'}   |   {'Ten SP'}   |   {'Don gia'}   |   {'So luong ton'}   |  {'Dinh muc toi thieu'}   |   {"Tong gia tri ton"}   |   {'Trang thai ton'}")
    for sp in danh_sach_sp:
        print(f"{sp['ma']}   {sp['name']}   {sp['gia']}   {sp['qty']}   {sp['dinhmuc']}   {sp['tong_val']}   {sp['trangthai']}")
        
def them_san_pham():
    ma_sp = input("Nhap ma san pham: ")
    for sp in danh_sach_sp:
        if sp['id'] == ma_sp:
            print("San pham da co ID")
            return
    name = input("nhap ten san pham: ")
    gia = input("nhap gia san pham: ")
    qty = input("nhap so luong san pham: ")
    dinhmuc = input("nhap dinh muc san pham: ")
    tong_val = input("Nhap tong gia tri ton: ")
    trangthai = input("Nhap trang thai ton kho: ")
    
    ma_sp = {
        "ma": ma_sp,
        "name": name,
        "gia": gia,
        "qty": qty,
        "dinhmuc": dinhmuc,
        "tong_val": tong_val,
        "trangthai": trangthai
    }
    danh_sach_sp.append(ma_sp)
    print("Da them san pham!")
    
def cap_nhat_san_pham():
    if not danh_sach_sp:
        print("Danh sach trong")
        return
    ma_tim = input("Nhap ma san pham can cap nhat")
    for sp in danh_sach_sp:
        if sp['ma'] == ma_tim:
            sp['gia'] = input("Nhap don gia moi")
            sp['qty'] = input("Nhap so luong moi")
            sp['dinhmuc'] = input("Nhap dinh muc moi")
            sp['tong_val'] = input("Nhap tong gia tri ton moi")
            sp['trangthai'] = input("Nhap trang thai ton kho moi")
            print("Cap nhat san pham thanh cong")
            return
    print("Khong tim thay san pham")
    
def xoa_san_pham():
    if not danh_sach_sp:
        print("Danh sach trong")
        return
    ma_tim = input("Nhap ma san pham can xoa: ")
    for sp in danh_sach_sp:
        if sp['ma'] == ma_tim:
            while True:
                xac_nhan = input("Ban co chac chan muon xoa san pham nay?")
                if xac_nhan == "Y":
                    danh_sach_sp.remove(sp)
                    print("Da xoa san pham")
                    return
                elif xac_nhan == "N":
                    print("Xoa san pham ko thanh cong")
                    return
                else:
                    print("Moi ban nhap dung 'Y' hoac 'N' ")
    print("Khong tim thay san pham can xoa")
    
def tim_kiem_san_pham():
    if not danh_sach_sp:
        print("Danh sach trong")
        return
    print("1. Tim kiem theo ma san pham")
    print("2. Tim kiem theo ten san pham")
    loaitim = input("Chon cach tim kiem: ")
    ket_qua = []
    if loaitim == '1':
        ma_can_tim = input("Nhap ma san pham can tim")
        for sp in danh_sach_sp:
            if sp['ma'] == ma_can_tim:
                ket_qua.append(sp)
    elif loaitim == '2':
        ten_can_tim = input("Nhap dung ten can tim: ")
        for sp in danh_sach_sp:
            if sp['name'] == ten_can_tim:
                ket_qua.append(sp)
    else:
        print("Lua chon ko phu hop")
        return
    
while True:
    print("HE THONG QUAN LY KHO HANG")
    print("1. Xem danh sach san pham")
    print("2.Them san pham moi")
    print("3. Cap nhat so luong va gia von")
    print("4.Xoa san pham")
    print("5.Tim kiem san pham")
    print("6.Thong ke trang thai kho hang")
    print("7.Phan loai trang thai tu dong")
    print("8.Thoat")
    luachon = input("Chon chuc nang: ")
    if luachon == "1":
        show_san_pham()
    elif luachon == "2":
        them_san_pham()
    elif luachon == "3":
        cap_nhat_san_pham()
    elif luachon == "4":
        xoa_san_pham()
    elif luachon == "5":
        tim_kiem_san_pham()
    elif luachon == "8":
        print("Tam biet~")
        break
    else:
        print("Lua chon ko dung ")