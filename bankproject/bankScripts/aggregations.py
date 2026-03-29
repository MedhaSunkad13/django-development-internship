from bankapp.models import Account, Loan, Transaction
from django.db.models import Count, Sum

active_accounts = Account.objects.filter(status='Active').values('accType').annotate(count=Count('status'))
print("\n Active Accounts: ")
print("*" * 30)
print(f"{'Account Type':<15} {'Count':<10}")
print("-" * 30)

total_active = 0

for account in active_accounts:
    print(f"{account['accType']:<15} {account['count']:<10}")
    total_active += account['count']
print("-" * 30)
print(f"\nTotal Active Accounts: {total_active:<10}")
print("*" * 30)

#Closed Accounts
closed_accounts = Account.objects.filter(status='Closed').values('accType').annotate(count=Count('status'))
print("\n Closed Accounts: ")
print("*" * 30)
print(f"{'Account Type':<15} {'Count':<10}")
print("-" * 30)

total_closed = 0

for account in closed_accounts:
    print(f"{account['accType']:<15} {account['count']:<10}")
    total_closed += account['count']
print("-" * 30)
print(f"\nTotal Closed Accounts: {total_closed:<10}")
print("*" * 30)

closed_loan_accounts = Loan.objects.values('loan_status').annotate(count=Count('loan_status'))
print("\n Closed Loan Accounts: ")
print("*" * 30)
print(f"{'Status':<15} {'Count':<10}")
print("-" * 30)

total = 0

for account in closed_loan_accounts:
    print(f"{account['loan_status']:<15} {account['count']:<10}")
    total += account['count']
print("-" * 30)
print(f"\nTotal Loan Accounts: {total:<10}")
print("*" * 30)

# tot_amt = Account.objects.aggregate(Sum('Balance'))
# print("Total amount available in the bank: ",tot_amt['Balance__sum'])

tot_amount = Account.objects.values('accType').annotate(sum = Sum('Balance'))
print("\n Available Balance: ")
print("-" * 32)
print(f"{'Account Type':<15} {'Total'}")

tot_Bal = 0
for t in tot_amount:
    print(f"{t['accType']:<15} {t['sum']}")
    tot_Bal += t['sum']
print("-" * 32)
print(f"\n Total Available Balance: {tot_Bal:<10}")
print("*" * 32)

highest_bal = Account.objects.values(
    'customerID__fullName'
).annotate(
    total_balance=Sum('Balance')
).order_by('-total_balance')[:2]

pending = Loan.objects.filter(
    loan_status="Active"
).aggregate(
    total_pending=Sum('loan_bal')
)

print("\nPending Receivables in the Bank")
print("-" * 40)

print(f"Total Pending Amount : {pending['total_pending']:.2f}")

print("-" * 40)

print("\nHighest Balance of Top 2 Customers")
print("-" * 50)

print(f"{'Customer Name':<20}{'Balance':<10}")
print("-" * 50)

for b in highest_bal:
    print(f"{b['customerID__fullName']:<20}{b['total_balance']:<10.2f}")

print("-" * 50)

highest_date = Transaction.objects.values(
    'transaction_date'
).annotate(
    total=Count('transaction_id')
).order_by('-total')[:1]


print("\nDate with Highest Number of Transactions")
print("-" * 50)

print(f"{'Date':<15}{'Transactions':<10}")
print("-" * 50)

for d in highest_date:
    print(f"{str(d['transaction_date']):<15}{d['total']:<10}")

print("-" * 50)