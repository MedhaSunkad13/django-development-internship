from demoapp.models import Payment, Order
from django.db.models import Count

allPayments = Payment.objects.filter(
    order__customer_name__city="Dharwad"
)

print("\nPayments from Dharwad:")
print("*" * 50)

for p in allPayments:
    print(f"Customer: {p.order.customer_name.custName}")
    print(f"Payment Date: {p.payment_date}")
    print(f"Mode: {p.mode}")
    print(f"Amount: {p.order.amount}")
    print("-" * 30)

allOrders = Order.objects.all()
print("\nOrders with Payment Details:")
print("*" * 50)

for o in allOrders:
    print(f"Order ID: {o.order_id}")
    print(f"Customer: {o.customer_name.custName}")
    print(f"Amount: {o.amount}")
    print("-" * 30)

customers = Order.objects.values(
    "customer_name__custName"
).annotate(
    total_orders=Count("order_id")
)

print("\nCustomer Order Counts:")
print("*" * 40)

for c in customers:
    print(f"Customer Name: {c['customer_name__custName']}")
    print(f"Total Orders: {c['total_orders']}")
    print("-" * 20)

allCustomers = Payment.objects.values(
    "customers_name__custName"
).annotate(
    total_payments=Count("order__order_id")
)

print("\nCustomer Payment Counts:")
print("*" * 40)

for p in allCustomers:
    print(f"Customer Name: {p['customers_name__custName']}")
    print(f"Total Payments: {p['total_payments']}")
    print("-" * 20)

allModes = Payment.objects.values(
    "mode"
).annotate(
    total_mode=Count("order__order_id")
)

print("\nPayment Mode Counts:")
print("*" * 40)
for m in allModes:
    print(f"Payment Mode: {m['mode']}")
    print(f"Total Payments: {m['total_mode']}")
    print("-" * 20)