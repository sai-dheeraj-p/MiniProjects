class WithdrawException(Exception):
    pass


class Banking:
    def __init__(self, acc_name, acc_balance):
        self.acc_name = acc_name
        self.acc_balance = acc_balance
        print(f"Account : {self.acc_name} created.")

    def get_balance(self):
        print(f"Account :{self.acc_name} , Balance :{self.acc_balance}")

    def deposit_money(self, deposit):
        self.acc_balance = self.acc_balance + deposit
        print("Deposit complete!")
        self.get_balance()

    def check_balance(self, amount):
        if self.acc_balance >= amount:
            return True
        else:
            raise WithdrawException("Insufficient balance!")

    def withdraw_money(self, withdraw):
        try:
            if self.check_balance(withdraw):
                self.acc_balance = self.acc_balance - withdraw
                print("Withdraw successful!")
                self.get_balance()

        except WithdrawException as error:
            print("Withdraw failed :",error)
            self.get_balance()

    def transfer_money(self, account, transfer):
        try:
            if self.check_balance(transfer):
                self.acc_balance = self.acc_balance - transfer
                account.deposit_money(transfer)
                self.get_balance()
        except WithdrawException as error:
            print("transfer failed :",error)
            self.get_balance()

class InterestAccount(Banking):
    def deposit_money(self,deposit):
        self.acc_balance=self.acc_balance+(deposit*1.05)
        print("Deposit complete!")
        self.get_balance()

class SavingAccount(InterestAccount):
    def check_balance(self, amount):
        if self.acc_balance >= (amount+5):
            return True
        else:
            raise WithdrawException("Insufficient balance!")

    def withdraw_money(self, withdraw):
        try:
            if self.check_balance(withdraw):
                self.acc_balance = self.acc_balance - (withdraw+5)
                print("Withdraw successful!")
                self.get_balance()

        except WithdrawException as error:
            print("Withdraw failed :", error)
            self.get_balance()

    def transfer_money(self, account, transfer):
        try:
            if self.check_balance(transfer):
                self.acc_balance = self.acc_balance - (transfer+5)
                account.deposit_money(transfer)
                self.get_balance()
        except WithdrawException as error:
            print("transfer failed :", error)
            self.get_balance()