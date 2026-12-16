# 02 — Retail Point-of-Sale (POS) Management System

**Role:** QA Tester & Object-Oriented Developer  
**Tech Stack:** Python 3, Object-Oriented Programming (OOP), UML Class Modelling, Functional QA Testing  

---

## Project Overview

A modular, console-based **Retail Point-of-Sale (POS) Management System** engineered using Object-Oriented Software Engineering principles to manage role-based staff access, product inventory, promotional coupons, multi-method checkout, and itemized receipts.

---

## Key Contributions

- **OOP Module Implementation (`coupon_receipt.py`):**
  - Implemented the `Coupon`, `CouponCatalog`, and `Receipt` classes supporting coupon code lookup, expiry-date and positive-value validation (`validate()`), transaction discount calculation (`apply()`), and formatted itemized receipt generation.
- **Functional & Boundary Quality Assurance (QA):**
  - Designed and executed structured QA test cases across **authentication (`Admin` / `Cashier` role flows)**, **inventory stock deduction**, **expired/invalid coupon edge cases**, and **checkout payment processing** to ensure defect-free transaction handling.

---

## System Architecture

- `main.py` — Application entry point, initial data seeding, and role routing
- `user_admin_cashier.py` — `User`, `Admin`, and `Cashier` classes with role-based workflows
- `product_catalog_inventory.py` — `Product`, `Catalog`, and real-time `Inventory` stock management
- `coupon_receipt.py` — `Coupon`, `CouponCatalog`, and `Receipt` classes *(Authored)*
- `saleTransaction_returnTransaction.py` — Sales and product return transaction processing
- `payment_cashPayment_cardPayment_checkPayment.py` — Polymorphic payment handling (Cash, Card, Check)
- `idgen.py` — Unique sequential ID generator for users, products, and transactions

---

## How to Run

```bash
python main.py
```

### Default Test Credentials
- **Admin:** `admin01` / `admin123`
- **Cashier:** `cashier01` / `cash123`
