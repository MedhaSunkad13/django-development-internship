from demoapp.models import Sale

rows = Sale.objects.select_related()
print("\n Purchase Details: ")
print("-" * 110)

for r in rows:
    print(f"customerName: {r.customer.customerName:<20} BookName: {r.book.bookName:<20} Quantity: {r.quantity:<20} Sale_Date: {r.sale_data}")