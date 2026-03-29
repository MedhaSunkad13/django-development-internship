from bankapp.models import Account

try:
    close_Acc = int(input("Account no. of the customer who's account is to be closed: "))
    Acc_num = Account.objects.get(accNo = close_Acc)

    if(Acc_num.Balance > 0):
        print("Account cannot be closed! Please withdraw full amount before closing the account")
    else:
        Acc_num.status = "Closed"
        Acc_num.save()
        print("Account closed")
except:
    print("Invalid Account number. Please try again")