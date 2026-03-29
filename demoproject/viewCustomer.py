from demoapp.models import Customer

rows = Customer.objects.all()

print("\n Customer Details: ")
print("-" * 100)
for r in rows:
    print(f"Name: {r.customerName:<15} Email: {r.email:<20} PhoneNo.: {r.phoneNo}")