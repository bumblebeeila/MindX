class HocSinh:
    def __init__(
        self, HoTen, DiaChi, 
        ChieuCao, CanNang, HocLuc, 
        DonViChieuCao = "m", DonViCanNang = "kg"
    ):
        self.HoTen    = HoTen
        self.DiaChi   = DiaChi
        self.ChieuCao = ChieuCao
        self.CanNang  = CanNang
        self.HocLuc   = HocLuc

        self.line = 40
        self.DonViCanNang = DonViCanNang
        self.DonViChieuCao = DonViChieuCao
        self.xuat_thong_tin()

    def cap_nhat_dia_chi(self, DiaChiMoi):
        print(f"-> Cập nhật địa chỉ thành {DiaChiMoi}")
        self.DiaChi = DiaChiMoi
        print("|= Thành công cập nhật địa chỉ =|\n")

    def cap_nhat_chi_so(self, ChieuCaoMoi, CanNangMoi):
        self.cap_nhat_chieu_cao(ChieuCaoMoi)
        self.cap_nhat_can_nang(CanNangMoi)

    def cap_nhat_chieu_cao(self, ChieuCaoMoi):
        print(f"-> Cập nhật chiều cao thành {ChieuCaoMoi}{self.DonViChieuCao}")
        if ChieuCaoMoi > 0: 
            self.ChieuCao = ChieuCaoMoi
            print("|= Thành công cập nhật chiều cao =|")
        else: 
            print("|- Chiều cao không hợp lệ -|")
        print()

    def cap_nhat_can_nang(self, CanNangMoi):
        print(f"-> Cập nhật cân nặng thành {CanNangMoi}{self.DonViCanNang}")
        if CanNangMoi > 0: 
            self.CanNang = CanNangMoi
            print("|= Thành công cập nhật cân nặng =|")
        else: 
            print("|- Cân nặng không hợp lệ -|")
        print()

    def cap_nhat_hoc_luc(self, HocLucMoi):
        self.HocLuc = HocLucMoi

    def xuat_thong_tin(self):
        print('_' * self.line)
        print(f"{"THÔNG TIN HỌC SINH":^{self.line}}")
        print(f"- Họ và Tên: {self.HoTen}")
        print(f"- Địa Chỉ: {self.DiaChi}")
        print(f"- Chiều Cao: {self.ChieuCao}{self.DonViChieuCao}")
        print(f"- Cân Nặng: {self.CanNang}{self.DonViCanNang}")
        print(f"- Học lực: {self.DiaChi}")
        print('_' * self.line, end = "\n\n")


hocSinh1 = HocSinh("Nguyễn Vũ Quốc Anh", "MindX", 1, 2, "Khá")
hocSinh1.cap_nhat_dia_chi("Gigamall")
hocSinh1.cap_nhat_chi_so(3, 4)
hocSinh1.cap_nhat_hoc_luc("Đạt")

hocSinh1.xuat_thong_tin()

hocSinh1.cap_nhat_chi_so(0, 0)
hocSinh1.xuat_thong_tin()