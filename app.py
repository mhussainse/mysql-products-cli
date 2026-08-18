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


get_all_products()