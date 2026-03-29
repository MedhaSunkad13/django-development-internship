from datetime import datetime
from decimal import Decimal
from bankapp.models import Loan, Customer

try:
    custid = int(input("Create loan account for which customerid? "))
    customer = Customer.objects.get(customer_id=custid)

    loan_amt = int(input("Enter the loan amount: "))
    intRate = Decimal(input("Enter the interest rate: "))

    if intRate < 1 or intRate > 5:
        exit(print("Enter interest rate between 1 and 5"))

    duration = int(input("Enter the loan duration in months: "))

    if duration < 6:
        exit(print("Loan duration should be greater than 6 months."))

    # Calculate Interest
    interest = (loan_amt * intRate * duration) / Decimal(100)

    total_payable = loan_amt + interest

    today = datetime.today()

    new_month = today.month - 1 + duration
    new_year = today.year + new_month // 12
    new_month = new_month % 12 + 1

    loan_repay_date = datetime(new_year, new_month, today.day).date()

    Loan.objects.create(
        custID=customer,
        loanAmt=loan_amt,
        int_rate=intRate,
        loan_repay_date=loan_repay_date,
        loan_payable=total_payable,
        loan_bal=total_payable,
        loan_status="Active"
    )

    print("\nLoan account created!")
    print("Loan Date -", today.date())
    print("Repayment Date -", loan_repay_date)
    print("Total Payable -", total_payable)

except Exception as e:
    print("Error occurred:", e)