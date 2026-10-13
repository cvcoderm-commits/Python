class MedicalStore:
    def __init__(self):
        self.medicines = {
            "Paracetamol": {"price": 20, "stock": 10},
            "Ibuprofen": {"price": 35, "stock": 10},
            "Amoxicillin": {"price": 50, "stock": 10},
            "Cough Syrup": {"price": 80, "stock": 10},
            "Vitamin C": {"price": 25, "stock": 10},
            "Insulin": {"price": 120, "stock": 10}
        }
        self.cart = {}

    def show_medicines(self):
        print("\nAvailable Medicines:")
        for name, info in self.medicines.items():
            print(f"{name} - ₹{info['price']} (Stock: {info['stock']})")

    def add_to_cart(self, med, quantity):
        med = med.title()
        if med in self.medicines:
            if self.medicines[med]["stock"] >= quantity:
                self.cart[med] = self.cart.get(med, 0) + quantity
                self.medicines[med]["stock"] -= quantity
                print(f"Added {quantity} x {med} to cart.")
            else:
                print(f"Only {self.medicines[med]['stock']} packs of {med} left.")
        else:
            print("Medicine not found.")

    def view_cart(self):
        if not self.cart:
            print("Cart is empty.")
            return
        print("\nYour Cart:")
        total = 0
        for med, qty in self.cart.items():
            price = self.medicines[med]["price"] * qty
            total += price
            print(f"{med} x {qty} = ₹{price}")
        print(f"Total: ₹{total}")

    def checkout(self):
        if not self.cart:
            print("Cart is empty.")
        else:
            self.view_cart()
            print("Purchase complete. Thank you.")
            self.cart.clear()

    # Admin Features
    def add_medicine(self, name, price, stock):
        name = name.title()
        if name in self.medicines:
            print("Medicine already exists. Use restock option.")
        else:
            self.medicines[name] = {"price": price, "stock": stock}
            print(f"Medicine {name} added.")

    def restock_medicine(self, name, quantity):
        name = name.title()
        if name in self.medicines:
            self.medicines[name]["stock"] += quantity
            print(f"Restocked {quantity} of {name}.")
        else:
            print("Medicine not found.")


def admin_panel(store):
    while True:
        print("\n--- Admin Panel ---")
        print("1. View Medicines")
        print("2. Add New Medicine")
        print("3. Restock Medicine")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == '1':
            store.show_medicines()
        elif choice == '2':
            name = input("Enter medicine name: ")
            try:
                price = int(input("Enter price: "))
                stock = int(input("Enter stock quantity: "))
                store.add_medicine(name, price, stock)
            except ValueError:
                print("Invalid input. Use numbers for price and stock.")
        elif choice == '3':
            name = input("Enter medicine name to restock: ")
            try:
                qty = int(input("Enter quantity to add: "))
                store.restock_medicine(name, qty)
            except ValueError:
                print("Invalid input.")
        elif choice == '4':
            print("Logging out from Admin.")
            break
        else:
            print("Invalid choice. Try again.")


def user_panel(store):
    while True:
        print("\n--- User Panel ---")
        print("1. View Medicines")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Logout")

        choice = input("Enter your choice: ")

        if choice == '1':
            store.show_medicines()
        elif choice == '2':
            med = input("Enter medicine name: ")
            try:
                qty = int(input("Enter quantity: "))
                store.add_to_cart(med, qty)
            except ValueError:
                print("Invalid quantity.")
        elif choice == '3':
            store.view_cart()
        elif choice == '4':
            store.checkout()
        elif choice == '5':
            print("Logging out from User.")
            break
        else:
            print("Invalid choice. Try again.")


def login(store):
    while True:
        print("\n=== Medical Store Login ===")
        print("1. Admin")
        print("2. User")
        print("3. Exit")

        choice = input("Select role: ")

        if choice == '1':
            username = input("Enter admin username: ")
            password = input("Enter admin password: ")
            if username == "admin" and password == "admin123":
                admin_panel(store)
            else:
                print("Incorrect admin credentials.")
        elif choice == '2':
            user_panel(store)
        elif choice == '3':
            print("Exiting application.")
            break
        else:
            print("Invalid option. Try again.")


# Start the app
store = MedicalStore()
login(store)
