from bankapp.models import Customer

customerInfo = Customer.objects.all()

print("\nCustomer Details:")
print("*" * 70)

print(f"{'Customer ID':<15}{'Customer Name':<20}{'City':<15}{'Country':<15}")
print("-" * 70)

# Rows
for c in customerInfo:
    print(f"{c.customer_id:<15}"
          f"{c.fullName:<20}"
          f"{c.city:<15}"
          f"{c.country:<15}")

print("*" * 70)