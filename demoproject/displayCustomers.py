from demoapp.models import Ocustomer

rows = Ocustomer.objects.all()

print("\n Customer Details: ")
print("*" * 50)
for r in rows:
    print(f"Customer_Name={r.custName}")