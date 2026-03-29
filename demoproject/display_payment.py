from demoapp.models import Payment

rows = Payment.objects.select_related()
print("\n Payment Details: ")
print("*" * 40)
for r in rows:
    print(f"Payment_Date: {r.payment_date} Mode: {r.mode} OrderId: {r.order.order_id} CustomerName: {r.customers_name.custName}")