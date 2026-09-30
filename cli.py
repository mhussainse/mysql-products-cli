from models import get_all_products, get_product_by_id, create_product, update_product, delete_product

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
        get_prod = get_all_products()
        print(get_prod)
    elif user_choice == 'b':
        product_id = int(input("Enter an id: "))
        get_prod_by_id = get_product_by_id(product_id)
        print(get_prod_by_id)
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
        get_prod_by_id = get_product_by_id(p_id)
        print(get_prod_by_id)
        if get_prod_by_id != "Product not found":
            name = input("Enter updated name: ")
            category = input("Enter updated category: ")
            price = int(input("Enter updated price: "))
            stock = int(input("Enter updated stock: "))
            brand = input("Enter updated brand: ")
            update_prod = update_product(name, category, price, stock, brand, p_id)
            print("Product Updated successfully.")
        else:
            print("Product not found.")
    elif user_choice == 'e':
        p_id = int(input("Enter product id: "))
        get_prod_by_id = get_product_by_id(p_id)
        if get_prod_by_id != "Product not found":
            print(get_prod_by_id)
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