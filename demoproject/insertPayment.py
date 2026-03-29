from demoapp.models import Ocustomer, Order, Payment

oc1 = Ocustomer.objects.get(custName="Alice")
o1 = Order.objects.get(order_id = 1)
p1 = Payment.objects.create(payment_date="2024-05-01", mode="Cash", order=o1, customers_name=oc1)

oc2 = Ocustomer.objects.get(custName="Raju")
o2 = Order.objects.get(order_id = 2)
p2 = Payment.objects.create(payment_date="2024-08-05", mode="Card", order=o2, customers_name=oc2)

oc3 = Ocustomer.objects.get(custName="John")
o3 = Order.objects.get(order_id = 3)
p3 = Payment.objects.create(payment_date="2024-10-09", mode="Cash", order=o3, customers_name=oc3)

oc4 = Ocustomer.objects.get(custName="Raju")
o4 = Order.objects.get(order_id = 4)
p4 = Payment.objects.create(payment_date="2024-11-20", mode="Card", order=o4, customers_name=oc4)

oc5 = Ocustomer.objects.get(custName="Alice")
o5 = Order.objects.get(order_id = 5)
p5 = Payment.objects.create(payment_date="2024-06-18", mode="Cash", order=o5, customers_name=oc5)

# Payment.objects.all().delete()