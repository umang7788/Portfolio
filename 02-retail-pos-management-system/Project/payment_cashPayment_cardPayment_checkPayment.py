# ******************************
# Class Payment, Class CashPayment, Class CardPayment, Class CheckPayment
# Implemented by Daniel Naseem Iman (103768)
# ******************************

from coupon_receipt import Receipt

class Payment:
    def __init__(self, paymentId, amount, paymentDate):
        self.paymentId = paymentId
        self.amount = float(amount)
        self.paymentDate = paymentDate

    # Abstract method, forces subclasses to implememt their own pay() logic
    def pay(self):
        raise NotImplementedError("Subclass must implement pay()")

    # Payment must be greater than 0
    def validatePayment(self):
        return self.amount > 0

    # Builds a dictionary of transaction details
    def generateReceipt(self, transaction):
        details = {
            "type": "Sale" if hasattr(transaction, "transid") else "Return",
            "id": getattr(transaction, "transid", getattr(transaction, "returnid", "")),
            "items": transaction.items,
            "amount": self.amount,
            "date": self.paymentDate,
            "paymentMethod": getattr(transaction, "paymentMethod", "N/A"),
        }
        return Receipt(details, f"RC-{self.paymentId}", self.paymentDate)

class CashPayment(Payment): # Inherits from class Payment
    def __init__(self, paymentId, amount, paymentDate, cashReceived):
        super().__init__(paymentId, amount, paymentDate)
        self.cashReceived = float(cashReceived)
        self.changeGiven = 0.0
        self.paymentStatus = False

    # Validates that enough cash was given
    def validatePayment(self):
        return self.cashReceived >= self.amount and super().validatePayment()

    # Process the payment, calculate change if valid, print confirmation or error
    def pay(self):
        if self.validatePayment():
            self.changeGiven = self.cashReceived - self.amount
            self.paymentStatus = True
            print(f"Paid RM{self.amount:.2f} by Cash. Change: RM{self.changeGiven:.2f}")
        else:
            print("Insufficient cash provided.")

    # Returns the change amount
    def calculateChange(self):
        return self.changeGiven

    # Checks if cash received is enough
    def verifyCash(self):
        return self.cashReceived >= self.amount

class CardPayment(Payment): # Inherits from class Payment
    def __init__(self, paymentId, amount, paymentDate, cardNumber, cardHolderName, cardType):
        super().__init__(paymentId, amount, paymentDate)
        self.cardNumber = cardNumber
        self.cardHolderName = cardHolderName
        self.cardType = cardType

    # Validates card number length
    def validatePayment(self):
        return len(self.cardNumber) in (15, 16) and super().validatePayment()

    # Process the card payment
    def pay(self):
        if self.validatePayment():
            print(f"Paid RM{self.amount:.2f} by {self.cardType} Card.")
        else:
            print("Invalid card details.")

    # Card validation
    def validateCard(self):
        return self.validatePayment()

    # Simulates authorization process
    def processAuthorization(self):
        return self.validatePayment()

class CheckPayment(Payment): # Inherits form class Payment
    def __init__(self, paymentId, amount, paymentDate, checkNumber, bankName, accountHolder):
        super().__init__(paymentId, amount, paymentDate)
        self.checkNumber = checkNumber
        self.bankName = bankName
        self.accountHolder = accountHolder

    # Validates that check number is numeric
    def validatePayment(self):
        return self.checkNumber.isdigit() and super().validatePayment()

    # Process check payment and prints confirmation or error
    def pay(self):
        if self.validatePayment():
            print(f"Paid RM{self.amount:.2f} by Check ({self.bankName}).")
        else:
            print("Invalid check details.")

    # Check validation
    def verifyCheck(self):
        return self.validatePayment()

    # Simulates recording check details for bookkeeping
    def recordCheckDetails(self):
        print(f"Check recorded: {self.checkNumber} - {self.bankName}")
