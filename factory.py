from abc import ABC , abstractmethod

class Payment(ABC):
    @abstractmethod

    def pay(self, amount):
        return NotImplementedError("subclass must implement this method")


class CreditCardPayment(Payment):

    def pay(self, amount):
        return f"paid {amount} using credit card."
    
class BitcoinPayment(Payment):

    def pay(self, amount):
        return f"pay {amount} using Bitcoin."


class PaypalPayment(Payment):

    def pay(self, amount):
        return f"pay {amount} using Paypal."
    
class BonkPayment(Payment):

    def pay(self, amount):
        return f"pay {amount} using Bonk."
    


class PaymentFactory:
    @staticmethod

    def cread_payment(method):
        if method == "CreditCard":
            return CreditCardPayment()
        
        elif method == "Bitcoin":
            return BitcoinPayment()
        
        elif method == "Paypal":
            return PaypalPayment()
        
        else:
           raise ValueError(f"unkound {method} Payment")
        


def Process_payment(method,amount):
    Payment = PaymentFactory.cread_payment(method)
    result = Payment.pay(amount)
    print(result)

    Process_payment ("CreditCart", 100)
    Process_payment ("Bitcoin", 200)
    Process_payment ("Paypal", 300)


