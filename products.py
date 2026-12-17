

from database import create_connection

def view_products():

    connection = create_connection()

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    print(f"{'ID':<5}{'Name':<15}{'Category':<18}{'Price':<15}{'Quantity':<10}")
    print("-" * 65)

    for product in products:
        print(f"{product[0]:<5}{product[1]:<15}{product[2]:<18}{product[3]:<15}{product[4]:<10}")
    

    cursor.close()
    connection.close()

def add_product():

    connection = create_connection()
    cursor = connection.cursor()

    name = input("Enter product name: ")
    category = input("Enter category: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    reorder_level = int(input("Enter reorder level: "))

    query = """
    INSERT INTO products
    (product_name, category, price, quantity, reorder_level)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (name, category, price, quantity, reorder_level)

    cursor.execute(query, values)
    connection.commit()

    print("Product added successfully!")

    cursor.close()
    connection.close()
def update_product():

    connection = create_connection()
    cursor = connection.cursor()

    product_id = int(input("Enter Product ID to update: "))

    new_price = float(input("Enter new price: "))
    new_quantity = int(input("Enter new quantity: "))

    query = """
    UPDATE products
    SET price = %s, quantity = %s
    WHERE product_id = %s
    """

    values = (new_price, new_quantity, product_id)

    cursor.execute(query, values)
    connection.commit()

    if cursor.rowcount > 0:
        print("Product updated successfully!")
    else:
        print("Product ID not found.")

    cursor.close()
    connection.close()
def delete_product():

    connection = create_connection()
    cursor = connection.cursor()

    product_id = int(input("Enter Product ID to delete: "))

    query = "DELETE FROM products WHERE product_id = %s"

    values = (product_id,)

    cursor.execute(query, values)
    connection.commit()

    if cursor.rowcount > 0:
        print("Product deleted successfully!")
    else:
        print("Product ID not found.")

    cursor.close()
    connection.close()
def search_product():
    product_id = int(input("Enter Product ID to search: "))
    connection = create_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM products WHERE product_id = %s"
    values = (product_id,)
    cursor.execute(query, values)
    product = cursor.fetchone()
    if product:
        print(f"Product found: {product[1]} - {product[2]} - ${product[3]} - Qty: {product[4]}")
    else:
        print("Product not found.")
    cursor.close()
    connection.close()
def low_stock_alert():

    connection = create_connection()
    cursor = connection.cursor()

    query = "SELECT * FROM products WHERE quantity <= reorder_level"

    cursor.execute(query)

    products = cursor.fetchall()

    print("\nLOW STOCK PRODUCTS")
    print("-" * 65)

    for product in products:
        print(f"ID: {product[0]} | Name: {product[1]} | Quantity: {product[4]} | Reorder Level: {product[5]}")

    cursor.close()
    connection.close()
