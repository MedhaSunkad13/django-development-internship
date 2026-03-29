#Joins

from demoapp.models import Order, Payment
from django.db.models import Avg, Min, Max, Sum, Count

print("\n Orders with Customer Details: (Inner Join) ")
rows = Order.objects.select_related("customer_name")
for r in rows:
    print(f"Order_id: {r.order_id} OrderDate: {r.order_date} CustomerName: {r.customer_name.custName}")


#Left Join
print("\n Orders with Customer Details (Left Join): ")
rows = Order.objects.select_related("customer_name").all()
for r in rows:
    print(f"Order_id: {r.order_id} OrderDate: {r.order_date} CustomerName: {r.customer_name.custName}")

allCustomers = Payment.objects.aggregate(Avg('mode'))