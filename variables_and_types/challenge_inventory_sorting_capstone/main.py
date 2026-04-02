# Lists of items and categories for slicing
items = "Bubblegum, Chocolate, Pasta"
categories = "Candy Aisle, Pasta Aisle"
candy1 = items[:9]
candy2 = items[11:20]
dry_goods = items[22:28]

category1 = candy1 + " " + candy2
category2 = dry_goods

category1 = ("Candy Aisle")
category2 = ("Pasta Aisle")

bubblegum_price = ("$1.50")
chocolate_price = ("$2.00")
pasta_price = ("$5.40")

print("We have " , candy1 ," For  " , bubblegum_price , "In the ", category1)
print("We have ", candy2 , "For ", chocolate_price, "In the ", category1)
print("We have ", dry_goods, "For ", pasta_price, "In the ", category2)
