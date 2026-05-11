expenses = []
total_expense = 0
while True:
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Total Expense")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        amount = float(input("Enter amount: "))
        
        category = input("Enter category: ")
        
        expenses .append([amount, category])
        
        total_expenses = total_expense + amount
        
        print("Expense Added Successfully!")
        
    elif choice == "2":
        print("\n--- Expense List ---")
        
        for expense in expenses:
            print("Amount:", expense[0] , "\ category:", expense[1])
                  
        print("Total Expense:", total_expense)
        
        print("Expenses:", expenses)
        
    elif choice == "3":
    
        print("Total Expense:", total_expense)
        
    elif choice == "4":
    
        print("Existing program...")
        break
    else:
        print("Invalid choice")