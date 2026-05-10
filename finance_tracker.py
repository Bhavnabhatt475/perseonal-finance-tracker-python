import json
import os

FILE = "transaction.json"

#---file handling-----

def load_data():
    if os.path.exists(FILE):
        try:
            with open(FILE,"r") as f:
                return json.load(f)
            
        except json.JSONDecodeError:
            return[]    

    return []

def save_data(transactions):
    with open(FILE,"w") as f:
        json.dump(transactions,f,indent=2)



def add_transaction():
    print("1, income")
    print("2,expenses")

    choice = input("Enter your choice(1-2)")

    if choice =="1":
        transaction_type = "income"
        category = input("Enter your income category: ")
        
        while True:
            try:
                amount = int(input("Enter your amount: "))

                if amount<0:
                     print("amount can not be negative")
                     continue
                break 

            except ValueError:
                print("invalid amount! enter the right amount")


        note = input("Enter your income note: ")

    elif choice =="2":
        transaction_type ="expense"
        category = input("Enter your category for expenses: ")

        while True:
            try:
                amount = int(input("Enter the amount of expenses: "))

                if amount<0:
                    print("amount can not be negative")
                    continue
                break

            except ValueError:
                print("invalid amount! put the right amount")

        note = input("Enter the expenses note: ")

    else:
        print("invalid choice!")
        return

    
    transaction_data = {
            "type":transaction_type,
            "category": category,
            "amount" :amount,
            "note" :note
            
    }
    
    transactions = load_data()
    transactions.append(transaction_data)
    save_data(transactions)
    print(f"transaction is added")



def view_transaction():
    transactions = load_data()
    if not transactions:
        print("transaction is empty")
        return
    print("---your finance---")

    for i, transaction in enumerate(transactions,1):
        print(
            f"{i}. {transaction['type']}|"
            f"{transaction['category']}|"
            f"{transaction['amount']} |"
            f"{transaction['note']}"

        )
    print(f"total transaction is: {len(transactions)}")
        

def show_summary():
    transactions = load_data()
    if not transactions:
        print("no transaction to show")
        return
    
    total_income = sum(
        transaction["amount"]
        for transaction in transactions
        if transaction["type"].lower() =='income'
        
    )

    

    total_expense = sum(
        transaction['amount']
        for transaction in transactions
        if transaction["type"].lower() =='expense'
    )



    balance = total_income - total_expense

    print(f"total expense: {total_expense}")
    print(f"total income: {total_income}") 
    print(f"your total balance is: {balance}")


def delete_transaction():
    transactions = load_data()

    if not transactions:
        print("no transactions to delete")
        return
    
    transaction_name = input("Enter transaction you want to delete: ").strip()

    for transaction in transactions: 
        if transaction["note"].lower() == transaction_name.lower():
             transactions.remove(transaction)
             save_data(transactions)
             print(f"{transaction_name} deleted")
             return
        
    print("Transaction not found")


def show_menu():
    # transactions = load_data()

    print("--------------------")
    print("--finance Tracker---")
    print("--------------------")

    while True:
        print("1. Add transaction")
        print("2. View transaction")
        print("3. Show summary") 
        print("4. Delete transaction")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice =="1":
            add_transaction()

        elif choice =="2":
            view_transaction()   

        elif choice =="3":
            show_summary()

        elif choice =="4":
            delete_transaction()

        elif choice =="5":
            print("Good byy")
            break

        else:
            print("invalid choice! Enter(1-5)")

show_menu()                         











        

    
