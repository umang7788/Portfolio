# ******************************
# Class User, Class Admin, Class Cashier
# Implemented by Wong Weng Mun (106728)
# ******************************

from datetime import datetime #Python library - used to record date/time
from idgen import next_id # Used to generate id
from saleTransaction_returnTransaction import SaleTransaction, ReturnTransaction
from payment_cashPayment_cardPayment_checkPayment import CashPayment, CardPayment, CheckPayment
from product_catalog_inventory import Product

class User:
    def __init__(self, userid, username, password, role):
        self.userid = userid
        self.username = username
        self.password = password
        self.role = role

    # Checks credentials
    def login(self, username,password): 
        return self.username == username and self.password == password

    # Prints log out message
    def logout(self):
        print(f"User '{self.username}' logged out.")

    # Displays the user's details
    def viewProfile(self):
        print("\n===== User Profile =====")
        print(f"User ID: {self.userid}")
        print(f"Username: {self.username}")
        print(f"Role: {self.role}")
        print("========================")

class Admin(User): #Inherits from class User
    def __init__(self, userid, username, password, role, adminid, department, email):
        super().__init__(userid, username, password, role)
        self.adminid = adminid
        self.department = department
        self.email = email

    # Shows menu for managing user, loops until admin chooses "5. Back"
    def manageUser(self, users, admins, cashiers):
        while True:
            print("\n=== Manage User ===")
            print("1. Add New User")
            print("2. Update User Details")
            print("3. Delete User")
            print("4. View User List")
            print("5. Back")
            opt = input("Enter option: ")

            # Add new user
            if opt == "1":
                role = input("Add admin or cashier?: ").strip().lower()
                if role == "admin":
                    username = input("Username: ")
                    password = input("Password: ")
                    department = input("Department: ")
                    email = input("Email: ")
                    aid = next_id("ADM", len(admins) + 1)
                    uid = f"U-{aid}"
                    new_admin = Admin(uid, username, password, "admin", aid, department, email)
                    admins.append(new_admin)
                    users.append(new_admin)
                    print("New admin added successfully!")
                elif role == "cashier":
                    username = input("Username: ")
                    password = input("Password: ")
                    start = input("Shift start (HH:MM): ")
                    end = input("Shift end (HH:MM): ")
                    try:
                        counterNo = int(input("Counter number: "))
                    except ValueError:
                        print("Invalid counter number.")
                        continue
                    cid = next_id("CSH", len(cashiers) + 1)
                    uid = f"U-{cid}"
                    new_cashier = Cashier(uid, username, password, "cashier", cid, (start, end), counterNo)
                    cashiers.append(new_cashier)
                    users.append(new_cashier)
                    print("New cashier added successfully!")
                else:
                    print("Invalid role.")

            # Update user details
            elif opt == "2":
                target_id = input("Enter admin ID or cashier ID to update: ").strip().upper()
                target_admin = next((a for a in admins if a.adminid == target_id), None)
                if target_admin:
                    new_username = input("New username (blank to skip): ")
                    if new_username: target_admin.username = new_username
                    new_department = input("New department (blank to skip): ")
                    if new_department: target_admin.department = new_department
                    new_email = input("New email (blank to skip): ")
                    if new_email: target_admin.email = new_email
                    print("Admin updated successfully!")
                else:
                    target_cashier = next((c for c in cashiers if c.cashierid == target_id), None)
                    if target_cashier:
                        new_username = input("New username (blank to skip): ")
                        if new_username: target_cashier.username = new_username
                        start = input("New shift start (HH:MM) or blank: ")
                        end = input("New shift end (HH:MM) or blank: ")
                        if start and end:
                            target_cashier.shiftSchedule = (start, end)
                        cn = input("New counter number or blank: ")
                        if cn:
                            try:
                                target_cashier.counterNo = int(cn)
                            except ValueError:
                                print("Invalid counter number.")
                        print("Cashier updated successfully!")
                    else:
                        print("User not found.")
                        
            # Delete user
            elif opt == "3":
                target_id = input("Enter admin ID or cashier ID to delete: ").strip().upper()
                admins_before = len(admins)
                admins[:] = [a for a in admins if a.adminid != target_id]
                cashiers_before = len(cashiers)
                cashiers[:] = [c for c in cashiers if c.cashierid != target_id]
                users[:] = [u for u in users if getattr(u, 'adminid', getattr(u, 'cashierid', None)) != target_id]
                if len(admins) != admins_before or len(cashiers) != cashiers_before:
                    print("Delete successfully!")
                else:
                    print("User not found.")

            # View all users
            elif opt == "4":
                print("ID\tUsername\tRole")
                for u in users:
                    print(f"{u.userid}\t{u.username}\t{u.role}")

            # Exit the loop
            elif opt == "5":
                break

    #Shows menu for security settings
    def configureSecurity(self, security):
        while True:
            print("\n=== Configure Security ===")
            print("1. Change password")
            print("2. Set login Attempts Limit")
            print("3. Back")
            sec = input("Enter option: ")

            # Change admin password
            if sec == "1":
                new_pass = input("Enter new password: ")
                self.password = new_pass
                print("Password has been changed successfully!")

            # Set maximum login attempts
            elif sec == "2":
                try:
                    security['login_attempts_limit'] = int(input("Enter attempts limit: "))
                    print("Set successfully!")
                except ValueError:
                    print("Invalid number.")

            # Exit the loop
            elif sec == "3":
                break

    # Shows menu for generating report    
    def generateReport(self, sales_history, returns_history):
        while True:
            print("\n=== Generate Report ===")
            print("1. Sales Report")
            print("2. Return Transaction Report")
            print("3. Back")
            rc = input("Enter option: ")
            # Print sales report
            if rc == "1":
                sales_report(sales_history)
            # Print return report
            elif rc == "2":
                returns_report(returns_history)
            # Exit
            elif rc == "3":
                break

class Cashier(User): #Inherits from class User
    def __init__(self, userid, username, password, role, cashierid, shiftSchedule, counterNo):
        super().__init__(userid, username, password, role)
        self.cashierid = cashierid
        self.shiftSchedule = shiftSchedule
        self.counterNo = counterNo

    def startSale(self):
        print(f"Cashier {self.cashierid} started a sale.")

    def returnSale(self):
        print(f"Cashier {self.cashierid} started a return.")

    def endShift(self):
        print(f"Cashier {self.cashierid} ended shift at counter {self.counterNo}.")

def admin_flow(logged_in_user, users, admins, cashiers, sales_history, returns_history, security):
    # Shows menu for admin panel
    while True:
        print("\n=== Admin Panel ===")
        print("1. View Profile")
        print("2. Manage User")
        print("3. Configure Security")
        print("4. Generate Report")
        print("5. Log out")
        choice = input("Enter option: ")

        # View user profile
        if choice == "1":
            logged_in_user.viewProfile()
            print(f"Department: {logged_in_user.department}")
            print(f"Email: {logged_in_user.email}")

        # Manage users
        elif choice == "2":
            logged_in_user.manageUser(users, admins, cashiers)

        # Configure security
        elif choice == "3":
            logged_in_user.configureSecurity(security)

        # Genrate Report
        elif choice == "4":
            logged_in_user.generateReport(sales_history, returns_history)

        # Exit
        elif choice == "5":
            logged_in_user.logout()
            break

def cashier_flow(logged_in_user, catalog, inventory, couponCatalog, sales_history, returns_history):
    ans = input("Start shift? (y/n): ").strip().lower()
    if ans != "y":
        # Shows menu
        while True:
            print("\n=== Menu ===")
            print("1. View Profile")
            print("2. Log Out")
            ch = input("Enter option: ")
            
            # View user profile
            if ch == "1":
                logged_in_user.viewProfile()
                print(f"Shift: {logged_in_user.shiftSchedule[0]} - {logged_in_user.shiftSchedule[1]}")
                print(f"Counter: {logged_in_user.counterNo}")
            # Exit
            elif ch == "2":
                logged_in_user.logout()
                return
        return

    # Shows cashier menu
    while True:
        print("\n=== Cashier Menu ===")
        print("1. View Profile")
        print("2. Manage Products")
        print("3. Make Sale")
        print("4. Process Return")
        print("5. End Shift")
        choice = input("Enter option: ")
        
        # View cashier profile
        if choice == "1":
            logged_in_user.viewProfile()
            print(f"Shift: {logged_in_user.shiftSchedule[0]} - {logged_in_user.shiftSchedule[1]}")
            print(f"Counter: {logged_in_user.counterNo}")

        # Mange products (add/update/delete)
        elif choice == "2":
            manage_products_menu(catalog, inventory)

        # Start sale
        elif choice == "3":
            trans_id = next_id("TRANS", len(sales_history) + 1)
            sale = SaleTransaction(trans_id)
            sale.cashierid = logged_in_user.cashierid

            while True:
                pid = input("Enter product ID (or 'd' to finish): ")
                if pid.lower() == "d":
                    break
                product = catalog.getProduct(pid)
                if not product:
                    print("Invalid product ID.")
                    continue
                try:
                    qty = int(input("Enter quantity: "))
                except ValueError:
                    print("Invalid quantity.")
                    continue
                sale.scanItem(product, qty, inventory)

            has_coupon = input("Has coupon? (y/n): ").strip().lower()
            if has_coupon == "y":
                code = input("Enter coupon code: ")
                coupon = couponCatalog.getCoupon(code)
                if coupon and coupon.validate():
                    sale.applyCoupon(coupon.getDiscountValue())
                    print(f"Coupon applied: -RM{coupon.getDiscountValue():.2f}")
                else:
                    print("Invalid or expired coupon.")

            amount = sale.calculateTotal()
            print("Choose payment method: 1.Card 2.Cash 3.Check")
            pm_choice = input("Enter choice: ")
            paymentDate = datetime.now()
            if pm_choice == "1":
                cardNumber = input("Card number (15/16 digits): ")
                cardHolderName = input("Card holder name: ")
                cardType = input("Card type (Visa/Master/etc): ")
                payment = CardPayment(next_id("PAY", len(sales_history)+len(returns_history)+1), amount, paymentDate, cardNumber, cardHolderName, cardType)
                sale.paymentMethod = "Card"
            elif pm_choice == "2":
                try:
                    cashReceived = float(input("Cash received: "))
                except ValueError:
                    cashReceived = 0.0
                payment = CashPayment(next_id("PAY", len(sales_history)+len(returns_history)+1), amount, paymentDate, cashReceived)
                sale.paymentMethod = "Cash"

            else:
                checkNumber = input("Check number: ")
                bankName = input("Bank name: ")
                accountHolder= input("Account holder: ")
                payment = CheckPayment(next_id("PAY", len(sales_history)+len(returns_history)+1), amount, paymentDate, checkNumber, bankName, accountHolder)
                sale.paymentMethod = "Check"

            payment.pay()
            sale.paymentid = payment.paymentId
            receipt = payment.generateReceipt(sale)
            receipt.printReceipt()
            sales_history.append(sale)

        # Return transaction
        elif choice == "4":
            ret_id = next_id("RET", len(returns_history) + 1)
            rtn = ReturnTransaction(ret_id)
            rtn.cashierid = logged_in_user.cashierid

            while True:
                pid = input("Enter product ID to return (or 'd' to finish): ")
                if pid.lower() == "d":
                    break
                product = catalog.getProduct(pid)
                if not product:
                    print("Invalid product ID.")
                    continue
                try:
                    qty = int(input("Enter quantity: "))
                except ValueError:
                    print("Invalid quantity.")
                    continue
                rtn.addReturnItem(product, qty, inventory)

            refund = rtn.calculateRefund()
            paymentDate = datetime.now()
            print("Select payment method: 1.Card 2.Cash 3.Check")
            pm_choice = input("Enter choice: ")
            if pm_choice == "1":
                cardNumber = input("Card number (15/16 digits): ")
                cardHolderName = input("Card holder name: ")
                cardType = input("Card type (Visa/Master/etc): ")
                payment = CardPayment(next_id("PAY", len(sales_history)+len(returns_history)+1),
                                      refund, paymentDate, cardNumber, cardHolderName, cardType)
                rtn.paymentMethod = "Card"
            elif pm_choice == "2":
                try:
                    cashProvided = float(input("Cash provided by store (for record): "))
                except ValueError:
                    cashProvided = refund
                payment = CashPayment(next_id("PAY", len(sales_history)+len(returns_history)+1), refund, paymentDate, cashProvided)
                rtn.paymentMethod = "Cash"
            else:
                checkNumber = input("Check number: ")
                bankName = input("Bank name: ")
                accountHolder = input("Account holder: ")
                payment = CheckPayment(next_id("PAY", len(sales_history)+len(returns_history)+1), refund, paymentDate, checkNumber, bankName, accountHolder)
                rtn.paymentMethod = "Check"

            payment.pay()
            rtn.paymentid = payment.paymentId
            receipt = payment.generateReceipt(rtn)
            receipt.printReceipt()
            returns_history.append(rtn)

        # Exit
        elif choice == "5":
            logged_in_user.endShift()
            logged_in_user.logout()
            break

def manage_products_menu(catalog, inventory):
    # Shows menu for manage product
    while True:
        print("\n=== Manage Products ===")
        print("1. Add product")
        print("2. Update Product")
        print("3. Delete Product")
        print("4. View Product List")
        print("5. Manage Stock Level")
        print("6. Back")
        opt = input("Enter option: ")

        # Add product
        if opt == "1":
            pid = input("Enter Product ID: ")
            name = input("Enter Product Name: ")
            try:
                price = float(input("Enter Product Price: "))
            except ValueError:
                print("Invalid price.")
                continue
            catalog.addProduct(Product(pid, name, price))
            inventory.addStock(pid, 0)
            print("Product added successfully!")

        # Update product
        elif opt == "2":
            pid = input("Enter Product ID to update: ")
            product = catalog.getProduct(pid)
            if product:
                new_name = input("Enter new name (blank to skip): ")
                if new_name:
                    product.name = new_name
                new_price = input("Enter new price (blank to skip): ")
                if new_price:
                    try:
                        product.updatePrice(float(new_price))
                    except ValueError:
                        print("Invalid price.")
                print("Updated successfully!")
            else:
                print("Product not found.")

        # Delete product
        elif opt == "3":
            pid = input("Enter Product ID to delete: ")
            if catalog.removeProduct(pid):
                inventory.stockLevel.pop(pid, None)
                print("Deleted successfully!")
            else:
                print("Product not found.")

        # View product list
        elif opt == "4":
            catalog.viewProductList(inventory)

        # Manage stock level (add/deduct)
        elif opt == "5":
            pid = input("Enter Product ID: ")
            action = input("Add or Deduct stock? (a/d): ")
            try:
                qty = int(input("Enter quantity: "))
            except ValueError:
                print("Invalid quantity.")
                continue
            if action.lower() == "a":
                inventory.addStock(pid, qty)
                print("Added successfully!")
            else:
                if inventory.deductStock(pid, qty):
                    print("Deducted successfully!")

        # Exit
        elif opt == "6":
            break

# Create sales report
def sales_report(sales_history):
    print("=== Sales Report ===")
    print("Date\tTransID\tCashierID\tItem(Qty)\tTotal\tPayment")
    for tx in sales_history:
        items_str = ", ".join([f"{i.product.name}({i.qty})" for i in tx.items])
        print(f"{tx.transDate.strftime('%Y-%m-%d')}\t{tx.transid}\t{tx.cashierid}\t{items_str}\tRM{tx.total:.2f}\t{tx.paymentMethod}")

# Create return transaction report
def returns_report(returns_history):
    print("=== Return Transaction Report ===")
    print("Date\tReturnID\tCashierID\tItem(Qty)\tRefund\tPayment")
    for tx in returns_history:
        items_str = ", ".join([f"{i.product.name}({i.qty})" for i in tx.items])
        print(f"{tx.returnDate.strftime('%Y-%m-%d')}\t{tx.returnid}\t{tx.cashierid}\t{items_str}\tRM{tx.refundAmount:.2f}\t{tx.paymentMethod}")

# Handles login attempts
def login(users, security):
    print("\n===== POS MANAGEMENT SYSTEM =====")
    print("Log in Page (Enter 'exit' to end)")
    attempts = 0
    limit = security.get('login_attempts_limit', 5)
    while attempts < limit:
        username = input("Username: ")
        if username.lower() == "exit":
            print("Goodbye...")
            return None
        password = input("Password: ")
        for u in users:
            if u.login(username, password):
                return u
        attempts += 1
        print(f"Invalid credentials! Attempts: {attempts}/{limit}\n")
    print("Too many failed attempts.\n")
    return None
