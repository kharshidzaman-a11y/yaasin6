snack_name  = "Chips" 
price       = 1.50
quantity    = 10
is_avaliable = True

print("Snack:", snack_name)
print("Price:", price)
print("Quantity:", quantity)
print("Available:", is_avaliable)

print(type(snack_name))
print(type(price))
print(type(quantity))
print(type(is_avaliable))

total = price * quantity
print("Total value: $", total)
print("Sale price: $", price - 0.25)
print("Double stock:", quantity * 2)

print("is price under $2?", price < 2)
print("More than 5 in stock?", quantity > 5)
print("Is price exactly $1.50?", price == 1.50)

shop_name = "Quick" + " " + "Bites"
print("Shop name:", shop_name)
print("Letters in the snack name:", len(snack_name))
print("First letter:", snack_name[0])

price_a = 1.50
price_b = 2.00
print("Before:", price_a, "and", price_b)

temp = price_a
price_a = price_b
price_b = temp
print("After:", price_a, "and", price_b)