# expense tracker project 

expenseslist = [] #list of  expenses in form of dictionary

print("Welcome to THe Expense Tracker! Kharcha thoda kam kiya karo 🤑")

while True: 
    print("===MENU===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice = int(input("Plase Enter Your Choice"))

 #ADD EXPENSE   
    if(choice ==1):
        date = input("Enter the date of the expense (DD-MM-YYYY): ")
        category = input("kis type  ka kharcha kiya hai?(eg: food, transport, entertainment): ")
        description = input("Enter a brief descriptio of the expense: ")
        amount= float(input("enter the amount of the expense:"))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount,
        }

        expenseslist.append(expense)
        print(" \n Done mitro & mitranio! Expense added successfully! ✅")

#VIEW ALL EXPENSES
    elif(choice==2):
        if (len (expenseslist)==0):
            print("No Expenses Added. Jao jakar phele kharcha karo! 😜")
        else:
            print("==== ye apaka khrcha hai mean expenses ====")   
            count= 1
            for eachExpense in expenseslist:
                print(f"Kharcha Number {count} -> {eachExpense['date']}, {eachExpense['category']}, {eachExpense['description']} - ₹{eachExpense['amount']}")
                count += 1

#VIEW TOTAL EXPENSES
    elif(choice == 3):
        total= 0
        for eachExpense in expenseslist:
            total = total + eachExpense["amount"]

            print(f"\n Total expense: ₹{total}")

#EXIT
    elif(choice == 4):
        print("Thanks for using the Expense Tracker! Kharcha kam karo, bachat badhao! 💰")
        break

    else:
        print("Invalid Choice! Please try again. Galat choice mat karo, sahi choose karo! 😅")