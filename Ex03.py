'''

input number room
ìf room id <= 0 -> error -> end
for i = 1 -> room id
    input so hang, so ghe
    if so hang <= 0 or so ghe <= 0 -> skip this room
    if so hang > 10 or so ghe > 10 -> dung chuong trinh
    print so do

'''
def print_seating_chart(so_hang, so_ghe):
    for _ in range(so_hang):
        print('*' * so_ghe)


def kiem_tra_so_luong_phong(so_phong):
    return so_phong > 0


def kiem_tra_du_lieu_phong(so_hang, so_ghe):

    if so_hang <= 0 or so_ghe <= 0:
        return 'khong_hop_le'
    if so_hang > 10 or so_ghe > 10:
        return 'qua_lon'
    return 'hop_le'


def main():
    so_phong = int(input("Nhập số lượng phòng học cần kiểm tra: "))

    if not kiem_tra_so_luong_phong(so_phong):
        print("Số lượng phòng học không hợp lệ")
        return

    for i in range(1, so_phong + 1):
        print(f"\n--- Phòng {i} ---")

        so_hang = int(input(f"Nhập số hàng ghế của phòng {i}: "))
        so_ghe = int(input(f"Nhập số ghế trên mỗi hàng của phòng {i}: "))

        trang_thai = kiem_tra_du_lieu_phong(so_hang, so_ghe)

        if trang_thai == 'khong_hop_le':
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        elif trang_thai == 'qua_lon':
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            return

        else:
            print(f"Sơ đồ chỗ ngồi phòng {i} ({so_hang}x{so_ghe}):")
            print_seating_chart(so_hang, so_ghe)


main()