students_list = [
    {
        "id": "SV001",
        "name": "Nguyen Van A",
        "math": 8,
        "physics": 7,
        "chemistry": 9,
        "medium": 8.0,
        "rank": "Gioi"
    }
]

def tinh_diem_tb(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def xep_loai(dtb):
    if dtb >= 8:
        return "Gioi"
    elif dtb >= 6.5:
        return "Kha"
    elif dtb >= 5:
        return "Trung binh"
    else:
        return "Yeu"


def hien_thi_danh_sach():
    if len(students_list) == 0:
        print("Danh sach rong!")
        return

    print("\n===== DANH SACH SINH VIEN =====")
    print("Ma SV\tTen SV\t\tToan\tLy\tHoa\tDTB\tHoc luc")

    for sv in students_list:
        print(
            f"{sv['id']}\t{sv['name']}\t{sv['math']}\t"
            f"{sv['physics']}\t{sv['chemistry']}\t"
            f"{sv['medium']}\t{sv['rank']}"
        )


def them_sinh_vien():
    ma_sv = input("Nhap ma sinh vien: ")

    for sv in students_list:
        if sv["id"] == ma_sv:
            print("Ma sinh vien da ton tai!")
            return

    ten = input("Nhap ten sinh vien: ")

    try:
        toan = float(input("Nhap diem Toan: "))
        ly = float(input("Nhap diem Ly: "))
        hoa = float(input("Nhap diem Hoa: "))
    except:
        print("Diem khong hop le!")
        return

    dtb = tinh_diem_tb(toan, ly, hoa)
    hoc_luc = xep_loai(dtb)

    sv_moi = {
        "id": ma_sv,
        "name": ten,
        "math": toan,
        "physics": ly,
        "chemistry": hoa,
        "medium": dtb,
        "rank": hoc_luc
    }

    students_list.append(sv_moi)
    print("Them sinh vien thanh cong!")


def cap_nhat_sinh_vien():
    ma_sv = input("Nhap ma sinh vien can cap nhat: ")

    for sv in students_list:
        if sv["id"] == ma_sv:

            try:
                sv["math"] = float(input("Nhap diem Toan moi: "))
                sv["physics"] = float(input("Nhap diem Ly moi: "))
                sv["chemistry"] = float(input("Nhap diem Hoa moi: "))
            except:
                print("Diem khong hop le!")
                return

            sv["medium"] = tinh_diem_tb(
                sv["math"],
                sv["physics"],
                sv["chemistry"]
            )

            sv["rank"] = xep_loai(sv["medium"])

            print("Cap nhat thanh cong!")
            return

    print("Khong tim thay sinh vien!")


while True:
    print("\n===== QUAN LY SINH VIEN =====")
    print("1. Hien thi danh sach")
    print("2. Them sinh vien")
    print("3. Cap nhat sinh vien")
    print("4. Xoa sinh vien")
    print("5. Tim kiem sinh vien")
    print("6. Thong ke hoc luc")
    print("7. Phan loai hoc luc")
    print("8. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        hien_thi_danh_sach()

    elif choice == "2":
        them_sinh_vien()

    elif choice == "3":
        cap_nhat_sinh_vien()

    elif choice == "8":
        print("Tam biet!")
        break

    else:
        print("Lua chon khong hop le!")