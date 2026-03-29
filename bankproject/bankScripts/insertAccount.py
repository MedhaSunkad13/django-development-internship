from bankapp.models import Account, Customer

try:
    cid = int(input("Create account for which customer id? "))
    customer = Customer.objects.get(customer_id=cid)

    account_type = input("Enter type of account (savings/current): ").upper()

    if account_type not in ["SAVINGS", "CURRENT"]:
        print("Please enter correct account type")
    else:
        Account.objects.create(
            customerID=customer,
            accType=account_type
        )

        print("Account created!")

except:
    print("Invalid Customer ID. Please try again")