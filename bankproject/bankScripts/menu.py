while True:

    print("\n 1. Customer")
    print("2. Account")
    print("3. Transactions")
    print("4. Loan")
    print("5. Account Statements")
    print("6. Bank Reports")
    print("7. Exit")

    choice_input = input("Enter your choice: ")

    if not choice_input.isdigit():
        continue

    choice = int(choice_input)

    if choice == 7:
        print("Exiting program...")
        break

    elif choice == 1:

        print("1. Create Customer")
        print("2. View Customer")

        option_input = input("Enter options between 1 and 2: ")

        if not option_input.isdigit():
            continue

        option = int(option_input)

        if option == 1:
            exec(open("bankScripts/insertCustomer.py").read())

        elif option == 2:
            exec(open("bankScripts/viewCustomer.py").read())


    elif choice == 2:

        print("1. Create Account")
        print("2. View All Account")
        print("3. Close Account")
        print("4. Search Account Details")

        option_input = input("Enter options between 1 & 4: ")

        if not option_input.isdigit():
            continue

        option = int(option_input)

        if option == 1:
            exec(open("bankScripts/insertAccount.py").read())

        elif option == 2:
            exec(open("bankScripts/viewAccount.py").read())

        elif option == 3:
            exec(open("bankScripts/closeAcc.py").read())

        elif option == 4:
            exec(open("bankScripts/searchAccount.py").read())


    elif choice == 3:

        print("1. Deposit")
        print("2. Withdraw")
        print("3. Loan Deposit")

        option_input = input("Enter options between 1 & 3: ")

        if not option_input.isdigit():
            continue

        option = int(option_input)

        if option == 1:

            print("1. Cash Deposit")
            print("2. Cheque Deposit")

            mode_input = input("Enter options between 1 & 2: ")

            if not mode_input.isdigit():
                continue

            mode = int(mode_input)

            if mode == 1 or mode == 2:
                exec(open("bankScripts/deposit.py").read())


        elif option == 2:
            exec(open("bankScripts/withdraw.py").read())


        elif option == 3:
            exec(open("bankScripts/repayLoan.py").read())


    elif choice == 4:

        print("1. Create Loan")
        print("2. View Loan")
        print("3. Search Loan Details")

        option_input = input("Enter options between 1 & 3: ")

        if not option_input.isdigit():
            continue

        option = int(option_input)

        if option == 1:
            exec(open("bankScripts/createLoan.py").read())

        elif option == 2:
            exec(open("bankScripts/viewLoan.py").read())

        elif option == 3:
            exec(open("bankScripts/searchLoan.py").read())


    elif choice == 5:

        print("1. Account Statement (Last 10 days)")
        print("2. Account Statement (Last 1 month)")
        print("3. Account Statement (Last 2 months)")

        option_input = input("Enter options between 1 & 3: ")

        if not option_input.isdigit():
            continue

        option = int(option_input)

        if option == 1:
            exec(open("bankScripts/last10Days.py").read())

        elif option == 2:
            exec(open("bankScripts/last30Days.py").read())

        elif option == 3:
            exec(open("bankScripts/last60Days.py").read())
    elif choice == 6:
        exec(open("bankScripts/aggregations.py").read())