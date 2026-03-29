from bankapp.models import Customer

n = int(input("How many customers? "))

for i in range(n):
    name = input("Enter full name: ").title()
    email = input("Enter email: ")
    phone = input("Enter phone no.: ")
    city = input("Enter city: ").title()
    country = input("Enter country: ").title()

    Customer.objects.create(
        fullName = name,
        email = email,
        phNo = phone,
        city = city,
        country = country
    )

# Customer.objects.all().delete()