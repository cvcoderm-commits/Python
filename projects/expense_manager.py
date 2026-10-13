import os
import mysql.connector

def connect_db():
    return mysql.connector.connect(host="localhost", user="root", password=os.getenv("MYSQL_PASSWORD", ""), database="finance_tracker")

def create_table():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            amount DECIMAL(10,2) NOT NULL,
            type ENUM('Income', 'Expense') NOT NULL
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def add_transaction():
    amount = float(input("Enter amount: "))
    type_ = input("Enter type (Income/Expense): ").capitalize()
    if type_ not in ["Income", "Expense"]:
        print("Invalid type! Enter 'Income' or 'Expense'.")
        return
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO transactions (amount, type) VALUES (%s, %s)", (amount, type_))
    conn.commit()
    cursor.close()
    conn.close()
    print("Transaction added successfully!")

def view_transactions():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions")
    transactions = cursor.fetchall()
    cursor.close()
    conn.close()
    if transactions:
        print("\nTransactions:")
        for t in transactions:
            print(f"ID: {t[0]}, Amount: {t[1]}, Type: {t[2]}")
    else:
        print("No transactions found.")

def update_transaction():
    view_transactions()
    trans_id = int(input("Enter transaction ID to update: "))
    new_amount = float(input("Enter new amount: "))
    new_type = input("Enter new type (Income/Expense): ").capitalize()
    if new_type not in ["Income", "Expense"]:
        print("Invalid type!")
        return
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE transactions SET amount=%s, type=%s WHERE id=%s", (new_amount, new_type, trans_id))
    conn.commit()
    cursor.close()
    conn.close()
    print("Transaction updated successfully!")

def delete_transaction():
    view_transactions()
    trans_id = int(input("Enter transaction ID to delete: "))
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM transactions WHERE id=%s", (trans_id,))
    conn.commit()
    cursor.close()
    conn.close()
    print("Transaction deleted successfully!")

def view_total_balance():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='Income'")
    total_income = cursor.fetchone()[0] or 0

    
    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='Expense'")
    total_expense = cursor.fetchone()[0] or 0
    cursor.close()
    conn.close()
    print(f"\nTotal Income: {total_income}")
    print(f"Total Expense: {total_expense}")
    print(f"Balance: {total_income - total_expense}")

def filter_transactions():
    type_ = input("Filter by (Income/Expense): ").capitalize()
    if type_ not in ["Income", "Expense"]:
        print("Invalid type!")
        return
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions WHERE type=%s", (type_,))
    transactions = cursor.fetchall()
    cursor.close()
    conn.close()
    if transactions:
        print(f"\n{type_} Transactions:")
        for t in transactions:
            print(f"ID: {t[0]}, Amount: {t[1]}")
    else:
        print(f"No {type_} transactions found.")

def main():
    create_table()
    while True:
        print("\n1. Add Transaction")
        print("2. View Transactions")
        print("3. Update Transaction")
        print("4. Delete Transaction")
        print("5. View Total Balance")
        print("6. Filter Transactions")
        print("7. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transactions()
        elif choice == "3":
            update_transaction()
        elif choice == "4":
            delete_transaction()
        elif choice == "5":
            view_total_balance()
        elif choice == "6":
            filter_transactions()
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.")

main()
