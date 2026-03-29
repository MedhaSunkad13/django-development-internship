from bankapp.models import Account

rows = Account.objects.select_related()

print("\nAccount Details:")
print("*" * 95)

print(f"{'Customer Name':<20}{'Account No':<12}{'Account Type':<15}{'City':<15}{'Country':<15}{'Balance':<12}{'Status':<10}")

print("-" * 95)

for r in rows:
    print(f"{r.customerID.fullName:<20}"
          f"{r.accNo:<12}"
          f"{r.accType:<15}"
          f"{r.customerID.city:<15}"
          f"{r.customerID.country:<15}"
          f"{r.Balance:<12.2f}"
          f"{r.status:<10}")

print("*" * 95)