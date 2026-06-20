exp = {}
print("Welcome to the Expense Tracker ")
while True:
    print("The features of Expense Tracker are : ")
    print("1. View Expenses ")
    print("2. Add Expense ")
    print("3. Delete Expense ")
    print("4. Show total expense ")
    print("5. Exit")
    ch = int(input("Enter your choice (1-5) : "))
    if ch == 1:
        if len(exp) == 0:
            print("Expense list is empty")
        else:
            print("\n--- Current Expenses ---")
            for category, amt in exp.items():
                print(f"{category}: Rs. {amt:.2f}")
    elif ch == 2:
        category = input("Enter category of expense to be added : ")
        amt = float(input(f"Enter amount of expense {category} : "))
        exp[category] = amt
        print(f"{category} expense of {amt} added ")
    elif ch == 3:
        category = input("Enter category of expense to delete : ")
        if category in exp:
            del exp[category]
            print(f"{category} expense deleted ")  
        else:
            print(f"{category} of expense not found ")
    elif ch == 4:
        total = sum(exp.values())
        print(f"The total expense is Rs. {total:.2f}")
    elif ch == 5:
        print(f"Thank you for using Expense Tracker")
        break
    else:
        print(f"Invalid choice! Please enter a valid choice") 