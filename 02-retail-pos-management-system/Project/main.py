from datetime import datetime, timedelta
from user_admin_cashier import Admin, Cashier, login, admin_flow, cashier_flow
from product_catalog_inventory import Product, Catalog, Inventory
from coupon_receipt import Coupon, CouponCatalog

# Initialize empty list for users, admins, cashiers
def seed_user_data():
    users = []
    admins = []
    cashiers = []

    # Admin
    admin = Admin("U-ADM01", "admin01", "admin123", "admin", "ADM01", "Operations", "admin01@gmail.com")
    admins.append(admin)
    users.append(admin)

    # Cashier
    cashier1 = Cashier("U-CASH01", "cashier01", "cash123", "cashier", "CASH01", ("10:00", "18:00"), 1)
    cashier2 = Cashier("U-CASH02", "cashier02", "cash456", "cashier", "CASH02", ("12:00", "20:00"), 2)
    cashiers.extend([cashier1, cashier2])
    users.extend([cashier1, cashier2])
    return users, admins, cashiers

# Creates a new catalog and inventory
def seed_catalog_inventory():
    catalog = Catalog()
    inventory = Inventory(minStock = 3, location = "Front Store")
    catalog.addProduct(Product("P01", "Milk", 4.50))
    inventory.addStock("P01", 10)
    catalog.addProduct(Product("P02", "Rice", 20.00))
    inventory.addStock("P02", 10)
    catalog.addProduct(Product("P03", "Egg", 12.00))
    inventory.addStock("P03", 20)
    return catalog, inventory

# Creates a CouponCatalog
def seed_coupon():
    couponCatalog = CouponCatalog()
    couponCatalog.addCoupon(Coupon("DISC5", 5.00, datetime.now() + timedelta(days=30)))
    couponCatalog.addCoupon(Coupon("WELCOME", 8.00, datetime.now() + timedelta(days=14)))
    return couponCatalog

def main():
    # Seed initial data
    users, admins, cashiers = seed_user_data()
    catalog, inventory = seed_catalog_inventory()
    couponCatalog = seed_coupon()
    sales_history = []
    returns_history = []
    security = {"login_attempts_limit": 5} # Set login attempts to 5

    #Infinite loop for login
    while True:
        result = login(users, security)
        if result is None: # If login fails or user exit, break out of loop
            break

        # Check the role of log_in_user
        logged_in_user = result
        if logged_in_user.role == "admin":
            admin_flow(logged_in_user, users, admins, cashiers, sales_history, returns_history, security)
        elif logged_in_user.role == "cashier":
            cashier_flow(logged_in_user, catalog, inventory, couponCatalog, sales_history, returns_history)

if __name__ == "__main__":
    main()
