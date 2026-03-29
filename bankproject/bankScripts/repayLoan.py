from bankapp.models import LoanTransaction, Loan

try:
    loanacc_no = int(input("Loan account number of loan holder: "))
    loan_holder = Loan.objects.get(loan_acc_no = loanacc_no)

    repaying_amt = int(input("Enter the amount to be repayed: "))
    if(repaying_amt > loan_holder.loan_bal) :
        print("Repayment amount exceeds outstanding loan balance.")
    else:
        newBalance = loan_holder.loan_bal - repaying_amt

        LoanTransaction.objects.create(
            loanAcc_No = loan_holder,
            Credit = repaying_amt,
            bal = newBalance
        )

        #update loan table
        loan_holder.loan_bal = newBalance
        loan_holder.save()
        print("Repayment Successful!")

        if(loan_holder.loan_bal == 0):
            loan_holder.loan_status = "Closed"
            loan_holder.save()
            print("Loan Account Closed!")

except Exception as e:
    print("Error Occurred: ", e)