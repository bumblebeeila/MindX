class BankAccount:
    def __init__(self, bank, name, number, money, currency='đ'):
        self.bank = bank
        self.name = name
        self.number = number
        self.money = money
        self.currency = currency

        self.line = len(self.bank) + 20
        self.show_account()

    def show_account(self):
        print('_' * self.line)
        print(self.bank.center(self.line))
        print(f"- Tên tài khoản: {self.name}")
        print(f"- Số tài khoản: {self.number}")
        print(f"- Số tiền: {self.get_money()}")
        print('_' * self.line, end="\n\n")

    def get_money(self):
        return self.format_money(self.money)

    def format_money(self, money):
        return f"{money:,}{self.currency}"

    def show_money(self):
        print("-> Hiện số tiền trong tài khoản")
        print(f"[ Số tiền: {self.get_money()} ]\n")

    def deposit(self, amount):
        print(f"-> Nạp {self.format_money(amount)}")

        if amount < 0:
            print("|- Vui lòng nhập một số dương -|\n")
            return

        self.money += amount

        print(f"|= Thành công nạp {self.format_money(amount)} =|")
        print(f"[ Số tiền: {self.get_money()} ]\n")
        
    def withdraw(self, amount):
        print(f"-> Rút {self.format_money(amount)}")
        
        if amount < 0:
            print("|- Vui lòng nhập một số dương -|\n")
            return

        if amount > self.money:
            print(text := "|- Tài khoản không đủ tiền -|")
            print(f"( {f'Thiếu {amount - self.money}{self.currency}':^{len(text) - 4}} )")
        else:
            self.money -= amount
            print(text := f"|= Thành công rút {self.format_money(amount)} =|")

        print(f"[ {f'Số tiền: {self.get_money()}':^{len(text) - 4}} ]\n")

acc1 = BankAccount("Vietcombank", "Joe", "0812345678", 10_000_000)

acc1.deposit(57_000_000)
acc1.deposit(-4_200_000)

acc1.withdraw(31_000_000)
acc1.withdraw(36_000_001)
acc1.withdraw(-1_000_000)

acc1.show_money() #67