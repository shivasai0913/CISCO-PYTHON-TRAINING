# # DAY 01: Product Details

# P_NAME='cellphone'
# P_ID= 1
# P_PRICE= 500
# P_QUANTITY= 10
# P_STATUS=True

# # print(P_NAME, "\n", P_ID,"\n", P_PRICE,"\n", P_QUANTITY, "\n", P_STATUS)


# # print("Product Details")
# # print("Name:", P_NAME)
# # print("ID:", P_ID)
# # print("Price:", P_PRICE)
# # print("Quantity:", P_QUANTITY)
# # print("Status:", P_STATUS)


# # MULTILINE STRING
# product_details = f"""
# Product Details
# ---------------------
# Name: {P_NAME}
# ---------------------
# ID: {P_ID}
# ---------------------
# Price: {P_PRICE}
# ---------------------
# Quantity: {P_QUANTITY}
# ---------------------
# Status: {P_STATUS}
# ---------------------
# """
# print(product_details)

# # CISCO SW DETAILS
# sw_name = 'Cisco Switch'
# sw_id = 101
# sw_price = 1500
# sw_quantity = 5
# sw_status = True

# sw_details = f"""
# Cisco Switch Details
# ---------------------
# Name: {sw_name}
# ---------------------
# ID: {sw_id}
# ---------------------
# Price: {sw_price}
# ---------------------
# Quantity: {sw_quantity}
# ---------------------
# Status: {sw_status}
# ---------------------
# """
# print(sw_details)

# # CISCO PRODUCTS
# cisco_products = [
# 	{"name": "Cisco Router", "id": 102, "price": 1200, "quantity": 8, "status": True},
# 	{"name": "Cisco Firewall", "id": 103, "price": 2500, "quantity": 3, "status": True},
# 	{"name": "Cisco Access Point", "id": 104, "price": 800, "quantity": 6, "status": True},
# ]

# for product in cisco_products:
# 	product_details = f"""
# Cisco Product Details
# ---------------------
# Name: {product['name']}
# ---------------------
# ID: {product['id']}
# ---------------------
# Price: {product['price']}
# ---------------------
# Quantity: {product['quantity']}
# ---------------------
# Status: {product['status']}
# ---------------------
# """
# 	print(product_details)



# # TYPE CASTING
# n = 54
# print(type(n))

# # -----> change to string
# n_str = str(n)
# print(type(n_str))

# # -----> change to float
# n_float = float(n)
# print(type(n_float))

# # -----> change to boolean
# n_bool = bool(n)
# print(type(n_bool))

# a=54
# float(a)
# print(type(a))

# # USER INPUT INPUT()
 

# sw_name = input("Enter switch name: ")
# sw_id = int(input("Enter switch ID: "))
# sw_price = float(input("Enter switch price: "))
# sw_quantity = int(input("Enter switch quantity: "))
# sw_status = bool(int(input("Enter switch status (1 for True, 0 for False): ")))

# print("-----------PRODUCT DETAILS------------")
# print("Switch Details")
# print("Name:", sw_name)
# print("ID:", sw_id)
# print("Price:", sw_price)
# print("Quantity:", sw_quantity)
# print("Status:", sw_status) 


# OPERATORS
# Arithmetic Operators
a = 10
a+=5
print(a)

# string concatenations
str1 = "Hello"
str2 = "World"
print(str1 + str(54) + str2)   # mention str() to convert number to string before concatenation


