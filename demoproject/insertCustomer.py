from demoapp.models import Customer

c1 = Customer.objects.create(customerName = "Kavya Sha", email = "Kavya@example.com", phoneNo="980765432")
c2 = Customer.objects.create(customerName = "Arjun Verma", email = "verma@example.com", phoneNo="880795432")
c3 = Customer.objects.create(customerName = "Richa Ghosh", email = "richa@example.com", phoneNo="780765432")