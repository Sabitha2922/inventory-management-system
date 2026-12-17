from database import create_connection
def record_sale():

    connection = create_connection()
    cursor = connection.cursor()

    print("\nRECORD NEW SALE")
    print("-" * 40)
    product_id = int(input("Enter Product ID: "))
    quantity_sold = int(input("Enter Quantity Sold: "))
    query = "SELECT product_name, price, quantity FROM products WHERE product_id = %s"

    cursor.execute(query, (product_id,))

    product = cursor.fetchone()
    if product is None:
        print("Product not found!")

        cursor.close()
        connection.close()
        return
    product_name = product[0]
    price = product[1]
    available_quantity = product[2]

    if quantity_sold <= 0:
        print("Quantity must be greater than zero!")
        cursor.close()
        connection.close()
        return

    if quantity_sold > available_quantity:
        print("Insufficient stock!")
        print("Available Quantity:", available_quantity)

        cursor.close()
        connection.close()
        return
        total_amount = price * quantity_sold
    total_amount = price * quantity_sold
    print("\nSALE DETAILS")
    print("-" * 40)
    print("Product Name:", product_name)
    print("Price per Unit:", price)
    print("Quantity Sold:", quantity_sold)
    print("Total Amount:", total_amount)
    query = """
        INSERT INTO sales
        (product_id, quantity_sold, sale_price, total_amount)
        VALUES (%s, %s, %s, %s)
    """

    values = (product_id, quantity_sold, price, total_amount)

    cursor.execute(query, values)
    update_query = """
        UPDATE products
        SET quantity = quantity - %s
        WHERE product_id = %s
    """

    cursor.execute(update_query, (quantity_sold, product_id))
    connection.commit()

    print("\nSale recorded successfully!")
    print("Remaining Stock:", available_quantity - quantity_sold)

    cursor.close()
    connection.close()

def view_sales():

    connection = create_connection()
    cursor = connection.cursor()

    query = """
        SELECT sales.sale_id, products.product_name,
               sales.quantity_sold, sales.sale_price,
               sales.total_amount, sales.sale_date
        FROM sales
        JOIN products
        ON sales.product_id = products.product_id
    """

    cursor.execute(query)

    sales = cursor.fetchall()

    print("\nSALES HISTORY")
    print("-" * 70)

    for sale in sales:
        print(
            f"Sale ID: {sale[0]} | "
            f"Product: {sale[1]} | "
            f"Quantity: {sale[2]} | "
            f"Price: {sale[3]} | "
            f"Total: {sale[4]} | "
            f"Date: {sale[5]}"
        )

    cursor.close()
    connection.close()

def sales_report():

    connection = create_connection()
    cursor = connection.cursor()

    query = """
        SELECT
            COUNT(*) AS total_sales,
            SUM(quantity_sold) AS total_items_sold,
            SUM(total_amount) AS total_revenue
        FROM sales
    """

    cursor.execute(query)

    report = cursor.fetchone()

    print("\nSALES REPORT")
    print("-" * 40)

    print("Total Sales:", report[0])
    print("Total Items Sold:", report[1])
    print("Total Revenue:", report[2])

    cursor.close()
    connection.close()
