# samll banking system with credit,debit,avl balanced,Accnum
class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.accountnum=acc

    #debitmethod
    def debit(self,amount):
        self.balance-=amount
        print("RS.",amount,"was debited")
        print("Amount remining after debeited:", self.get_balance())
    #creditmethod
    def credit(self,amount):
        self.balance+=amount
        print("RS.",amount,"was credit")
        print("Amount remining after credited:", self.get_balance())

    def get_balance(self):
        return self.balance


acc1=Account(10000,678977854)
print("Your Account Number is:",acc1.accountnum)
acc1.debit(2345)
acc1.credit(8987876)
print("Total reaming balanced:",acc1.balance)
        