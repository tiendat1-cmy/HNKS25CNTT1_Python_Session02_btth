full_name = input("Nhập tên bệnh nhân :")
year = int(input("Nhập năm sinh :"))
date = int(input("Nhập số ngày bị bệnh :"))
temperature = float(input("Nhập nhiệt độ cơ thể  :"))
expense = float(input("Nhập chi phí khám :" ))


# tính  năm hiện tại 
from datetime import datetime

nam_hien_tai = datetime.now().year


if (
    full_name == "" or full_name.isspace()
    or year < 1900 or year > nam_hien_tai
    or date < 0
    or temperature < 30 or temperature > 45
    or expense <= 0
):
    print("Lỗi: dữ liệu không hợp lệ !")
else :
    # tính tuổi bệnh nhân 
    tuoi = nam_hien_tai - year
    # tính phụ phí 
    phu_phi = expense * 0.1
    # tinh tong chi phi 
    tong_chi_phi = expense + phu_phi
    # kiểm tra tình trạng sức khỏe

    if temperature > 38 and date > 3:
        tinh_trang = "Nguy hiểm"
    elif temperature > 38 :
        tinh_trang = "Sốt cao"
    elif temperature > 37.5 :
        tinh_trang = "Sốt nhẹ"
    else :
        tinh_trang = "Bình thường"
    # đánh giá độ ưu tiên 
    if tinh_trang == "Nguy hiểm" :
        if tuoi > 60 :
            uu_tien =  "Cấp cứu"
        else :
              uu_tien =  "Ưu tiên cao"
    else :
        uu_tien=  "Bình thường"

#  toán tử 3 ngôi 
    muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"
    print("\n----KẾT QUẢ ----")

    print("Tên bệnh nhân:", full_name)
    print("Tuổi:", tuoi)
    print("Số ngày bị bệnh:", date)
    print("Nhiệt độ:", temperature, "°C")

    print("Tình trạng sức khỏe:", tinh_trang)
    print("Mức độ ưu tiên:", uu_tien)

    print("Chi phí khám:", expense)
    print("Phụ phí:", phu_phi)
    print("Tổng chi phí:", tong_chi_phi)

    print("Mức chi phí:", muc_chi_phi)