class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000
    def __init__(self, account_number, account_name):
        self.__account_number = account_number
        self.__account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, name : str):
        self.__account_name = name.strip().upper()
    
    @staticmethod
    def  validate_account_number(account_number : str):
        if account_number.isdigit() and len(account_number) == 10:
            return True
        else:
            return False

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if self.__balance < (amount + self.transaction_fee):
            print("Số dư không đủ!")
            return
        else:
            self.__balance -= amount
            print("Rút tiền thành công")

    def display_info(self):
        print(f"""
Tên ngân hàng: {self.bank_name}
Số TK: {self.__account_number}
Tên chủ TK: {self.__account_name}
Số dư hiện tại: {self.__balance}
        """)    


def main():
    current_account = None
    while True:
        print(""" 
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
        """)

        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case "1":
                while True:
                    account_number_input = input("Số tài khoản: ")
                    account_name_input = input("Tên tài khoản: ")

                    if BankAccount.validate_account_number(account_number_input):
                        new_account = BankAccount(account_number_input, account_name_input)
                        new_account.account_name = account_name_input
                        current_account = new_account
                        print("Mở tài khoản thành công!")
                        break
                    else:
                        print("Số tài khoản không hợp lệ!")
            case "2":
                if current_account is None:
                    print("Vui lòng mở tài khoản (Chức năng 1) trước")
                else:
                    current_account.display_info()
            case "3":
                if current_account is None:
                    print("Vui lòng mở tài khoản (Chức năng 1) trước")
                else:
                    type_trans = input("1. Nạp tiền\n2. Rút tiền\nChọn loại giao dịch (1-2): ")
                    amount = int(input("Nhập số tiền giao dịch: "))
                    if type_trans == "1":
                        current_account.deposit(amount)
                    else:
                        current_account.withdraw(amount)
                    print(f"Số dư mới: {current_account.balance:,} VND")
            case "4":
                new_name = input("Nhập tên mới: ")
                current_account.account_name = new_name
                print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")
            case "5":
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
                new_fee = int(input("Nhập phí giao dịch mới: "))
                if BankAccount.update_transaction_fee(new_fee):
                    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")
            case "6":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()