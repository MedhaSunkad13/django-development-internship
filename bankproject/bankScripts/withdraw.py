from bankapp.models import Account, Transaction

try:
    account_No = int(input("Account number for withdrawal: "))
    accid = Account.objects.get(accNo=account_No, status = 'Active')
    amt = int(input("Enter the amount to be withdrawn: "))

    if(amt > accid.Balance):
        print("Insufficient Balance. Please enter a smaller amount")
    else:
        #update transaction table
        newbalance=accid.Balance-amt

        Transaction.objects.create(
            acc_no = accid,
            debit = amt,
            balance=newbalance
        )

        #update account table
        accid.Balance=newbalance
        accid.save()
        # print(accid)
        print("Withdrawal successful.")

except Exception as e:
    print("Error occurred:", e)