from django.db import models

# Create your models here.
class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True)
    fullName = models.CharField(max_length=50)
    email = models.EmailField(unique=True, max_length=50)
    phNo = models.CharField(max_length=10)
    city = models.CharField(max_length=20)
    country = models.CharField(max_length=20)
    Date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.fullName} {self.email} {self.phNo}"

class Account(models.Model):
    accNo = models.BigAutoField(primary_key=True)
    customerID = models.ForeignKey(Customer, on_delete=models.CASCADE)
    accType = models.CharField(max_length=7)
    Balance = models.DecimalField(default=5000, decimal_places=2, max_digits=100)
    date_opened = models.DateField(null=True, blank=True)
    status = models.CharField(default="Active")

    def __str__(self):
        return f"{self.accNo} {self.customerID} {self.accType} {self.status} {self.Balance}"

class Transaction(models.Model):
    transaction_id = models.AutoField(primary_key=True)
    acc_no = models.ForeignKey(Account, on_delete=models.CASCADE)
    debit = models.DecimalField(decimal_places=2, max_digits=12, default=0)
    credit = models.DecimalField(decimal_places=2, max_digits=12, default=0)
    transaction_date = models.DateField(null=True, blank=True)
    transaction_mode = models.CharField(max_length=15)
    balance = models.DecimalField(decimal_places=2, max_digits=100) #After transaction

    def __str__(self):
        return f"{self.transaction_id} {self.acc_no} {self.transaction_mode} {self.balance}"

class Loan(models.Model):
    loan_acc_no = models.AutoField(primary_key=True)
    custID = models.ForeignKey(Customer, on_delete=models.CASCADE)
    loanAmt = models.PositiveIntegerField()
    int_rate = models.DecimalField(decimal_places=2, max_digits=100)
    loan_date = models.DateField(null=True, blank=True)
    loan_repay_date = models.DateField()
    loan_payable = models.DecimalField(decimal_places=2, max_digits=100)
    loan_bal = models.DecimalField(decimal_places=2, max_digits=100)
    loan_status = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.loan_acc_no} {self.custID} {self.loanAmt} {self.int_rate} {self.loan_date}"
    
class LoanTransaction(models.Model):
    transactionID = models.AutoField(primary_key=True)
    loanAcc_No = models.ForeignKey(Loan, on_delete=models.CASCADE)
    Credit = models.DecimalField(decimal_places=2, max_digits=100)
    transactionDate = models.DateField(null=True, blank=True)
    payment_mode = models.CharField(max_length=15)
    bal = models.DecimalField(decimal_places=2, max_digits=100)

    def __str__(self):
        return f"{self.transactionID} {self.loanAcc_No} {self.Credit}"