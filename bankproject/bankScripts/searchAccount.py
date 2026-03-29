from bankapp.models import Account

try:
    customers_id = int(input("Enter customer id to search account for: "))
    customers = Account.objects.select_related().get(customerID=customers_id)

    print("\nAccount Details:")
    print("*" * 95)

    print(f"{'Customer Name':<20}{'Account No':<12}{'Account Type':<15}{'City':<15}{'Country':<15}{'Balance':<12}{'Status':<10}")

    print("-" * 95)

    print(f"{customers.customerID.fullName:<20}"
            f"{customers.accNo:<12}"
            f"{customers.accType:<15}"
            f"{customers.customerID.city:<15}"
            f"{customers.customerID.country:<15}"
            f"{customers.Balance:<12.2f}"
            f"{customers.status:<10}")

    print("*" * 95)
except Exception as e:
    print("Error occurred: ", e)
