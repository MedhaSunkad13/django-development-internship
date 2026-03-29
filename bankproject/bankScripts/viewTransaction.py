from bankapp.models import Transaction

rows = Transaction.objects.select_related('acc_no')

print("\nTransaction Details:")
print("*" * 110)

print(f"{'Transaction Id':<15}"
      f"{'Account No':<15}"
      f"{'Mode':<12}"
      f"{'Amount':<15}"
      f"{'Balance':<15}"
      f"{'Status':<12}"
      f"{'Date':<15}")

print("-" * 110)

for r in rows:
    if r.credit and r.credit > 0:
        amount = r.credit 
    else:
        amount = r.debit

    print(f"{r.transaction_id:<15}"
          f"{r.acc_no.accNo:<15}"
          f"{r.transaction_mode:<12}"
          f"{amount:<15.2f}"
          f"{r.balance:<15.2f}"
          f"{r.acc_no.status:<12}"
          f"{r.transaction_date}")

print("*" * 110)