#Sample Dictionary
products = {
    'Laptop': 1200,
    'smartphone': 900,
    'Tablet': 700,
    'earphone': 300
}
#Reminder: Laptop =key. 1200 =value.


#Looping Over Values -Kung ang kailangan mo lang ay ang values o prices, gamitin ang .values().
for price in products.values():
    print(price)
#Explanation: 
#products.values() – kinukuha ang lahat ng values.
#price – temporary variable na tatanggap ng bawat value.
#print(price) – ipapakita ang current value.


#Looping Over Keys -Kung keys naman ang kailangan mo, gamitin ang .keys().
for product in products.keys():
    print(product)
#May shortcut din: puwede mong gamitin ang dictionary mismo nang walang .keys().
for product in products:
    print(product)
#same Output lang
#Pero mas useful kung paghiwalayin natin ang key at value:
for product, price in products.items():
    print(product, price)
#Important: Laging key muna bago value sa items().


#Applying Changes to Every Value
products = {
    'Laptop': 1200,
    'smartphone': 900,
    'Tablet': 700,
    'earphone': 300
}
for product, price in products.items():
    products[product] = round(price * 0.9)

print(products)
#What happened?
#Kinukuha ng items() ang product at price.
#Kinukuha ng price * 0.8 ang discounted price.
#Ginagamit ang round() para gawing nearest integer.
#Ina-update ang value gamit ang products[product] = ....


#Using enumerate() with Dictionaries. -Ginagamit ito kapag kailangan mo ng counter o index habang naglo-loop.
for product in enumerate(products):
    print(product)
#Bakit may numbers?.
#Dahil ang enumerate() ay nagbibigay ng counter na nagsisimula sa 0 by default.
#Puwede rin nating paghiwalayin ang index at product:
for index, product in enumerate(products):
    print(index, product)


#enumerate() with values and items. -Puwede rin itong gamitin kasama ang .values() at .items().
#With .values():
for index, price in enumerate(products.values()):
    print(index, price)

#With .items():
for index, price in enumerate(products.values()):
    print(index, product)


#Customizing the Starting Count
#By default, nagsisimula sa 0 ang enumerate().
#Pero puwede mong baguhin ang starting count sa pamamagitan ng second argument.
for index, product in enumerate(products.items(), 1):
    print(index, product)
#Ibig sabihin, sa 1 magsisimula ang counter sa halip na 0.


#PRACTICE TITI
com_parts = {
    'ramburat': 1000000,
    'ssdede': 19000,
    'gputa': 50000
}
print(com_parts)