from demoapp.models import Ocustomer, Order 

oc1 = Ocustomer.objects.get(custName="Alice")
o1 = Order.objects.create(order_id=1, order_date="2025-01-05", amount=540, customer_name=oc1)

oc2 = Ocustomer.objects.get(custName="Raju")
o2 = Order.objects.create(order_id=2, order_date="2025-08-05", amount=460, customer_name=oc2)

oc3 = Ocustomer.objects.get(custName="John")
o3 = Order.objects.create(order_id=3, order_date="2025-01-09", amount=750, customer_name=oc3)

oc4 = Ocustomer.objects.get(custName="Raju")
o4 = Order.objects.create(order_id=4, order_date="2025-11-20", amount=280, customer_name=oc4)

oc5 = Ocustomer.objects.get(custName="Alice")
o5 = Order.objects.create(order_id=5, order_date="2025-06-18", amount=600, customer_name=oc5)

# Order.objects.all().delete()
