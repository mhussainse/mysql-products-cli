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

def create_product(name, category, price, stock, brand):
    add_product = "INSERT INTO products (name, category, price, stock, brand) VALUES (%s, %s, %s, %s, %s)"
    arg = name, category, price, stock, brand

    mycursor.execute(add_product, arg)
    mydb.commit()

    result = mycursor.lastrowid
    return result

# new_product_id = create_product("Iphone 16", "Mobile", 15000, 24, "Iphone")
# get_row = get_product_by_id(new_product_id)
# print(get_row)

def update_product(name, category, price, stock, brand, id):
    update_query = "UPDATE products SET name = %s, category = %s, price = %s, stock = %s, brand = %s WHERE id = %s"
    arg = name, category, price, stock, brand, id

    mycursor.execute(update_query, arg)
    mydb.commit()
    result = mycursor.rowcount
    return result

def delete_product(product_id):
    del_query = "DELETE FROM products WHERE id = %s"
    mycursor.execute(del_query, (product_id,))
    mydb.commit()

    result = mycursor.rowcount
    return result

# delete = delete_product(1)
# print(delete)




# rows = update_product("Samsung j7", "Mobile", 4500, 20, "Samsung", 50)
# print(rows)

# get_all_products()
# product = get_product_by_id(3)
# print(product)


menu = '''a. List products
b. Find a product by ID
c. Add a product
d. Update a product
e. Delete a product
f. Exit'''

x = True
while x == True:
    print(menu)
    user_input = input("Choose an option: ")
    user_choice = user_input.lower()
    if user_choice == 'a':
        get_all_products()
    elif user_choice == 'b':
        product_id = int(input("Enter an id: "))
        result = get_product_by_id(product_id)
        print(result)
    elif user_choice == 'c':
        name = input("Enter product name: ")
        category = input("Enter product category: ")
        price = int(input("Enter product price: "))
        stock = int(input("Enter stock: "))
        brand = input("Enter product brand: ")
        c_product_id = create_product(name, category, price, stock, brand)
        print(c_product_id)
    elif user_choice == 'd':
        p_id = int(input("Enter product id: "))
        product = get_product_by_id(p_id)
        print(product)
        if product != "Product not found":
            name = input("Enter updated name: ")
            category = input("Enter updated category: ")
            price = int(input("Enter updated price: "))
            stock = int(input("Enter updated stock: "))
            brand = input("Enter updated brand: ")
            update_product(name, category, price, stock, brand, p_id)
            print("Product Updated successfully.")
        else:
            print("Product not found.")
    elif user_choice == 'e':
        p_id = int(input("Enter product id: "))
        product = get_product_by_id(p_id)
        if product != "Product not found":
            print(product)
            del_confirm = input("Do you really want to delete this product? (yes/no): ")
            if del_confirm == "yes":
                del_product = delete_product(p_id)
                print(del_product)
            elif del_confirm == "no":
                print("Product will not be deleted")
        else:
            print("Product not found.")
    elif user_choice == 'f':
        print("Exiting...")
        x = False
    else:
        print("Please select from the given options.")