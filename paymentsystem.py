class upi:
    def cash(self):
        print("upi method")

class creditcart(upi):
    def cash(self,pay):
        self.name=pay
        print(f"creditcart method value is {self.name}")
    
class cashpay(creditcart):
    def cash(self,pay,):
        self.name=pay
        print(f"cash method value is {self.name} ")

up=upi()
cr=creditcart()
cp=cashpay()
up.cash()
cr.cash("cash")
cp.cash("3000")