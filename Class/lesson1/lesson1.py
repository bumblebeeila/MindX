def printLine(amount, sequence = "="):
    print(sequence * amount)

# class Student:
#     def __init__(self, name, age, iq = 200):
#         self.name = name
#         self.age = age
#         self.iq = iq

#     def info(self):
#         print(f"Tên của đối tượng là: ({self.name})")
#         print(f"Tuổi của đối tượng là: ({self.age})")
#         print(f"IQ của đối tượng là: ({self.iq})")

#     def update_IQ(self, newIQ):
#         self.iq = newIQ
#         print(f"Đã cập nhật IQ cho đối tượng {self.name}")

# a = Student("Tùng", 200)
# b = Student("Quốc Anh", 1000)

# a.info()
# printLine(30)
# b.info()

# printLine(30)
# a.update_IQ(100)
# a.info()

printLine(20)

# Bài 1
class Pet:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Tên: {self.name}")
        print(f"Tuổi: {self.age}")

pet1 = Pet("Milo", 2)
pet1.introduce()

printLine(20)

# Bài 2
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def show_info(self):
        print(f"Hãng: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Năm: {self.year}")

car1 = Car(
    "Toyota",
    "Camry",
    2025
)

car1.show_info()

printLine(20)

# Bài 3
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def show_info(self):
        print(f"Sản phẩm: {self.name}")
        print(f"Giá: {self.price}")
        print(f"Số lượng: {self.quantity}")

    def total_price(self):
        return self.price * self.quantity

product1 = Product(
    "Keyboard",
    500000,
    3
)

product1.show_info()
print(f"Tổng tiền: {product1.total_price()}")

printLine(20)

# Bài 4
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

rect1 = Rectangle(5, 3)

print(f"Diện tích: {rect1.area()}")
print(f"Chu vi: {rect1.perimeter()}")

printLine(20)

# Bài 5
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount >= 0: self.balance  += amount
        else: self.withdraw(amount)

    def withdraw(self, amount):
        if amount <= self.balance: self.balance -= amount

    def show_balance(self):
        print(f"Số dư: {self.balance}")

account1 = BankAccount(
    "An",
    1000000
)

account1.deposit(500000)
account1.withdraw(300000)
account1.show_balance()

printLine(20)

# Bài 6
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def show_info(self):
        print(f"Tên: {self.name}")
        print(f"Điểm: {self.score}")

    def check_result(self):
        print("kết quả:", end = " ")

        if self.score >= 5: print("Đạt")
        else: print("Chưa đạt")

student1 = Student("An", 8)
student2 = Student("Bình", 4)
student3 = Student("Minh", 7)

students = [
    student1,
    student2,
    student3
]

for index, student in enumerate(students):
    student.show_info()
    student.check_result()
    if index != (len(students) - 1): printLine(15, "-")

printLine(20)