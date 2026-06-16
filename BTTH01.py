from typing import Optional

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, value):
        if type(value) is not str or value.strip() == "":
            print("Tên tài khoản không được để trống")
            return
        cleaned = " ".join(value.split()).upper()
        self._account_name = cleaned

    @staticmethod
    def validate_account_number(account_number):
        return type(account_number) is str and account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if type(new_fee) is not int or new_fee < 0:
            return False
        cls.transaction_fee = new_fee
        return True

    def deposit(self, amount):
        if type(amount) is not int or amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if type(amount) is not int or amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        total_charge = amount + BankAccount.transaction_fee
        if self.__balance < total_charge:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False
        self.__balance -= total_charge
        return True

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def format_vnd(amount):
    return f"{amount:,}"


def main():
    current_account: Optional[BankAccount] = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                if not BankAccount.validate_account_number(acc_num):
                    print("Số tài khoản không hợp lệ!")
                    print("Số tài khoản phải gồm đúng 10 chữ số.")
                    continue
                acc_name = input("Nhập tên chủ tài khoản: ")
                current_account = BankAccount(acc_num, acc_name)
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {current_account.account_number}")
                print(f"Tên chủ tài khoản: {current_account.account_name}")
                break

        elif choice == "2":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
            else:
                current_account.display_info()

        elif choice == "3":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")
            tx_type = input("Chọn loại giao dịch (1-2): ").strip()
            if tx_type not in {"1", "2"}:
                print("Lựa chọn không hợp lệ")
                continue
            try:
                amount = int(input("Nhập số tiền giao dịch: ").strip())
            except ValueError:
                print("Số tiền giao dịch phải là số nguyên hợp lệ")
                continue

            if tx_type == "1":
                success = current_account.deposit(amount)
                if success:
                    print(f"Nạp tiền thành công: +{format_vnd(amount)} VND")
                    print(f"Số dư mới: {format_vnd(current_account.balance)} VND")
            else:
                fee = BankAccount.transaction_fee
                success = current_account.withdraw(amount)
                if success:
                    print(f"\nRút tiền thành công: -{format_vnd(amount)} VND")
                    print(f"Phí giao dịch: {format_vnd(fee)} VND")
                    print(f"Số dư mới: {format_vnd(current_account.balance)} VND")
                else:
                    print(f"Số dư mới: {format_vnd(current_account.balance)} VND")

        elif choice == "4":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
            new_name = input("Nhập tên mới: ")
            old_name = current_account.account_name
            current_account.account_name = new_name
            if current_account.account_name != old_name:
                print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

        elif choice == "5":
            print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {format_vnd(BankAccount.transaction_fee)} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: ").strip())
            except ValueError:
                print("Phí giao dịch không hợp lệ")
                continue
            if new_fee < 0:
                print("Phí giao dịch không được âm")
                print(f"Phí giao dịch hiện tại vẫn là  {format_vnd(BankAccount.transaction_fee)} VND")
                continue
            BankAccount.update_transaction_fee(new_fee)
            print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {format_vnd(BankAccount.transaction_fee)} VND")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại !")


if __name__ == "__main__":
    main()
