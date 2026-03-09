# Product Price Storage
# Objective: To store product prices in a list and calculate total and average price.

price = []

print("Welcome To The Product Price Storage Program")
print("Enter The Prices Of 5 Products")

price1 = float(input("Enter The Price Of Product 1:"))
price.append(price1)

price2 = float(input("Enter The Price Of Product 2:"))
price.append(price2)

price3 = float(input("Enter The Price Of Product 3:"))
price.append(price3)

price4 = float(input("Enter The Price Of Product 4:"))
price.append(price4)

price5 = float(input("Enter The Price Of Product 5:"))
price.append(price5)

print("\nProduct Price List:")
print(price)

print("\nIndividual Product Prices:")
print("Product 1 Price:", price[0])
print("Product 2 Price:", price[1])
print("Product 3 Price:", price[2])
print("Product 4 Price:", price[3])
print("Product 5 Price:", price[4])

# Calculate Total
total = price[0] + price[1] + price[2] + price[3] + price[4]
print("\nTotal Of Prices:", total)

# Calculate Average
average = total/5
print("\nAverage Of Prices:", average)

print("Thanks For Using Product Price Storage Program")
