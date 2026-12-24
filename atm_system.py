# ATM SYSTEM BY KARTIK
# NOTE : IT IS JUST AN VIRTUAL PROGRAM FOR PRACTICE,THUS THE ABOVE INFORMATION NOT CONATIN ANY SENSITIVE INFORMATION
# THE ABOVE INFO IS JUST FOR AN EXAMPLE TO UNDERSTANDING OF PROGRAM THANK YOU...

print('''welcome to the "PLAYBOLD CO.OPERATIVE BANK LIMITED" ''')
print("ACTIONS YOU CAN PERFORM :")
print("-------------DISPLAY------------")

balance = 120300

while True:

    print("\n1.check balance\n2.deposit_money\n3.Withdraw_money\n4.exit\n5.check_for_insufficient_balance")

    try:
        ch = int(input("\nENTER OPERATION YOU WANT TO PERFORM:"))
    except ValueError:
        print("invalid operation")
        continue

    match ch:

        case 1:
            print("\n----BALANCE CHECKING-----")
            name = input("\nenter name of the account holder (only first name required) :")

            try:
                pin = int(input("enter 4 digit pin:"))
            except ValueError:
                print("invalid..!")
                continue

            try:
                account_number = int(input("enter 10 digit account number:"))
            except ValueError:
                print("invalid..!")
                continue

            if name == "kartik" and pin == 2208 and account_number == 1234567890:
                print("\nbalance fetched sucessfully...!")
                print("\nbalance = ", balance)

            elif name != "kartik" and pin == 2208 and account_number == 1234567890:
                print("\ninvalid name")

            elif name == "kartik" and pin != 2208 and account_number == 1234567890:
                print("\ninvalid pin")

            elif name == "kartik" and pin == 2208 and account_number != 1234567890:
                print("\ninvalid account number")

            else:
                print("\nsometing went wrong try again")

        case 2:
            print("\n--------deposit money--------")
            print("\nenter your bank account number :")

            try:
                account_number = int(input())
            except ValueError:
                print("invalid")
                continue

            if account_number == 1234567890:

                try:
                    add_balence = int(input("\nenter amount you want to deposit in bank :"))
                except ValueError:
                    print("invalid...!")
                    continue

                if add_balence > 0:
                    balance = add_balence + balance
                    print("\namount added sucessfully in acount is =", balance)
                    print("\ntotal balance :", balance)

                else:
                    print("\ninavlid to add..sorry")

            else:
                if account_number < 0 or account_number != 1234567890:
                    print("\ninvaild account number")

        case 3:
            print("\n--------Withdraw money--------")

            try:
                Withdraw = int(input("\nenter money you want to withdraw: "))
            except ValueError:
                print("Invalid input! Enter numbers only.")
                continue

            if Withdraw > 0 and Withdraw <= balance:

                try:
                    pin = int(input("\nenter 4 digit pin: "))
                except ValueError:
                    print("invalid...!")
                    continue

                if pin == 2208:
                    balance -= Withdraw
                    print("\nmoney withdrawn successfully")
                    print("\ntotal_balance:", balance)

                else:
                    print("\ninvalid pin")

            else:
                if Withdraw > balance:
                    print("\ninsufficient balence to withdraw")
                else:
                    print("error withdrwal amount")

        case 4:
            print("\nyou are sucessfully exited")
            print("\nthank you")
            break

        case 5:
            print("\n------------sufficient balence check----------")
            print("\nenter your 4 digit pin")

            try:
                pin = int(input())
            except ValueError:
                print("invalid..!")
                continue

            print("\nenter 10 digit account number :")

            try:
                account_number = int(input())
            except ValueError:
                print("invalid")
                continue

            if pin == 2208 and account_number == 1234567890:

                if balance > 0 and balance > 1000:
                    print("\nsufficient balence..", balance)

                else:
                    print("\ninsufficient balence")

            else:
                if pin != 2208 and account_number != 1234567890:
                    print("\ninvalid account_number & pin")

                else:
                    print("\nsomething went wrong try again")

        case _:
            print("\ninvalid operation")