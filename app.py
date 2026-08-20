import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root@123",
    database = "ecommerce"
)

mycursor = mydb.cursor()

def get_all_products():
    mycursor.execute("SELECT * FROM products")

    result = mycursor.fetchall()

    for i in result:
        print(i)

def get_product_by_id(product_id):
    mycursor.execute("SELECT * FROM products WHERE id = %s", (product_id,))
    result = mycursor.fetchone()
    not_found = "Product not found"
    if result:
        return result
    else:
        return not_found

    

# get_all_products()
product = get_product_by_id(5)
print(product)
