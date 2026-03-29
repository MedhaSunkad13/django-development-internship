from bankapp.models import Account, Transaction

try:
    accNumber = int(input("Account number for the transaction to be made: "))
    acc = Account.objects.get(accNo=accNumber, status = 'Active')
    amount = int(input("Enter the amount to be deposited: "))
    mode = input("Enter the mode of deposit: ").upper()
        
    newbalance = acc.Balance + amount
 
    Transaction.objects.create(
        acc_no = acc,                                        
        credit = amount,
        transaction_mode = mode,
        balance = newbalance
    )
              
    #update accounts table
    acc.Balance = newbalance
    acc.save()
    # print(acc)
    print("Deposit successful.")
    
except Exception as e:
    print("Error occurred:", e)