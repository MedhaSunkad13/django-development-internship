from demoapp.models import Order

rows = Order.objects.select_related()
print("\n Order Details: ")
print("*" * 50)
for r in rows:
    print(f"Order_id: {r.order_id} OrderDate: {r.order_date} Amount: {r.amount} CustomerName: {r.customer_name.custName}")