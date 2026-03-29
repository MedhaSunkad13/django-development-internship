from bankapp.models import Loan

try:
    customer_ID = int(input("Enter the customer id you want to search for: "))
    cust = Loan.objects.select_related('custID').get(custID=customer_ID)

    print(f"\nLoan Details of Customer {cust.custID.fullName}")
    print("*" * 120)

    print(f"{'Loan Acc No':<12}"
        f"{'Customer Name':<20}"
        f"{'Loan Amount':<15}"
        f"{'Interest Rate':<15}"
        f"{'Loan Date':<15}"
        f"{'Repay Date':<15}"
        f"{'Loan Payable':<15}"
        f"{'Loan Balance':<15}"
        f"{'Status':<10}")

    print("-" * 120)

    print(f"{cust.loan_acc_no:<12}"
      f"{cust.custID.fullName:<20}"
      f"{cust.loanAmt:<15}"
      f"{cust.int_rate:<15}"
      f"{str(cust.loan_date):<15}"
      f"{str(cust.loan_repay_date):<15}"
      f"{cust.loan_payable:<15.2f}"
      f"{cust.loan_bal:<15.2f}"
      f"{cust.loan_status:<10}")

    print("*" * 120)
except Exception as e:
    print("Error occurred: ", e)