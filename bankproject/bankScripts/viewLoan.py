from bankapp.models import Loan

rows = Loan.objects.select_related('custID')

print("\nLoan Details:")
print("*" * 110)

print(f"{'Loan Acc No':<15}"
      f"{'Customer Name':<20}"
      f"{'Loan Amt':<15}"
      f"{'Loan Date':<15}"
      f"{'Repay Date':<15}"
      f"{'Balance':<15}"
      f"{'Status':<10}")

print("-" * 110)

for r in rows:
    print(f"{r.loan_acc_no:<15}"
          f"{r.custID.fullName:<20}"
          f"{r.loanAmt:<15}"
          f"{str(r.loan_date):<15}"
          f"{str(r.loan_repay_date):<15}"
          f"{r.loan_bal:<15.2f}"
          f"{r.loan_status:<10}")

print("*" * 110)