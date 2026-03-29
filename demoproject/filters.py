from demoapp.models import Order, Payment

#Filters
print("\n Orders by Alice: ")
allOrders = Order.objects.filter(customer_name="Alice")
for i in allOrders:
    print(f"{i.order_id} {i.order_date} {i.amount} {i.customer_name} ")

print("\n Mode of Payment: ")
modes = Payment.objects.filter(mode="Cash")
for m in modes:
    print(f"{m.customers_name} {m.mode}")

print("\n Orders greater than 500")
orders = Order.objects.filter(amount__gt=500)
for o in orders:
    print(f"{o.customer_name} {o.amount}")

print("\n Orders in January 2025")
orders_in_jan = Order.objects.filter(order_date__year=2025, order_date__month=1)
for j in orders_in_jan:
    print(f"{j.order_date} {j.customer_name}")

print("\nAll Payments:")
payments = Payment.objects.all()
for p in payments:
    print(p.mode)

# print(Payment.objects.count())