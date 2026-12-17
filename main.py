print("Welcome to Inventory Management System")
print("Project setup successful!")
from products import (
    view_products,
    add_product,
    update_product,
    delete_product,
    search_product,
    low_stock_alert
)

from sales import (
    record_sale,
    view_sales,
    sales_report
)


def main():

    while True:

        print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
        print("1. View Products")
        print("2. Add Product")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Search Product")
        print("6. Low Stock Alert")
        print("7. Record Sale")
        print("8. View Sales History")
        print("9. Sales Report")
        print("10. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            view_products()

        elif choice == "2":
            add_product()

        elif choice == "3":
            update_product()

        elif choice == "4":
            delete_product()

        elif choice == "5":
            search_product()

        elif choice == "6":
            low_stock_alert()

        elif choice == "7":
            record_sale()

        elif choice == "8":
            view_sales()

        elif choice == "9":
            sales_report()

        elif choice == "10":
            print("Thank you for using Inventory Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()