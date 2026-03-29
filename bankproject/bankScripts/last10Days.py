from bankapp.models import Account, Transaction
import datetime

try:
    accStmt = int(input("Account no. of the customer who's account statement is to be displayed: "))

    Accno = Account.objects.get(accNo=accStmt)

    # Date calculation
    today = datetime.date.today()
    last_10_days = today - datetime.timedelta(days=10)

    customerDetails = Transaction.objects.filter(
        acc_no=Accno,
        transaction_date__gte=last_10_days
    ).order_by('-transaction_date')

    print("\nAccount Statement (Last 10 Days)")
    print("*" * 120)

    print(f"{'Customer Name':<20}"
        f"{'City':<15}"
        f"{'Account No':<12}"
        f"{'Type':<12}"
        f"{'Date':<15}"
        f"{'Mode':<12}"
        f"{'Debit':<12}"
        f"{'Credit':<12}"
        f"{'Balance':<12}")

    print("-" * 120)

    for c in customerDetails:
        print(f"{c.acc_no.customerID.fullName:<20}"
            f"{c.acc_no.customerID.city:<15}"
            f"{c.acc_no.accNo:<12}"
            f"{c.acc_no.accType:<12}"
            f"{str(c.transaction_date):<15}"
            f"{c.transaction_mode:<12}"
            f"{c.debit:<12.2f}"
            f"{c.credit:<12.2f}"
            f"{c.balance:<12.2f}")

    print("*" * 120)
except Exception as e:
    print("Error Occurred:", e)