from demoapp.models import Ocustomer

c1 = Ocustomer.objects.create(custName = "Alice", email = "Alice@example.com", city="Dharwad")
c2 = Ocustomer.objects.create(custName = "Raju", email = "raju@example.com", city="Bengaluru")
c3 = Ocustomer.objects.create(custName = "John", email = "john@example.com", city="Mysuru")