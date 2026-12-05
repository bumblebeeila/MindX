# ### Lesson 2: Kế thừa ####

# class Students:
#     def __init__(self, name, age, born_city):
#         self.name = name
#         self.age = age
#         self.born_city = born_city
    
#     def print_born_city(self):
#         print(self.born_city)
    
#     # def ...
#     # filter born_city = "HCM" or "Ho Chi Minh" or "Ho Chi Minh City"
#     def filter_born_city(self):
#         if self.born_city in ["HCM", "Ho Chi Minh", "Ho Chi Minh City"]:
#             print("people live in hcm city: ",self.name, self.age, self.born_city)

# ## Ke thua
# class Students_international(Students):
#     def __init__(self, name, age, born_city, country):
#         super().__init__(name, age, born_city)
#         self.country = country # thuoc tinh moi cua lop con
    
#     def print_country(self):
#         print(self.country)
        
# student5 = Students_international("Anh", 13 , "HCM", "USA")
# student5.filter_born_city()
# student5.print_country()
  
# # Create object
# student1 = Students("Dat", 13 , "HCM")
# student2 = Students("Tung", 13 , "HCM")
# student3 = Students("Phong", 13 , "HCM")
# student4 = Students("Nguyen van A", 20 , "Dong Nai")

# lopA = [student1, student2, student3, student4]
# for student in lopA:
#     student.filter_born_city()

class Xe:
    def __init__(self, hang, mau_sac, gia_tien):
        self.hang = hang
        self.mau_sac = mau_sac
        self.gia_tien = gia_tien

    def khoi_dong(self):
        print(f"Xe {self.hang} đang khởi động")

class XeDap(Xe):
    def __init__(self, hang, mau_sac, gia_tien):
        super().__init__(hang, mau_sac, gia_tien)

    def dap_bang_hai_chan(self):
        print(f"Xe {self.hang} đang đạp về phía trước")

class XeHoi(Xe):
    def __init__(self, hang, mau_sac, gia_tien):
        super().__init__(hang, mau_sac, gia_tien)

    def chay_bang_bon_banh(self):
        print(f"Xe {self.hang} đang chạy về phía trước bằng động cơ")

