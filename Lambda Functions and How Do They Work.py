#Lamda function ay para mag-create ng anonymous function using another 1 line code

#Regular Function using def
def square(num):
    return num ** 4
print(square(2))
#def — ginagamit para gumawa ng function.
#square — pangalan ng function.
#num — parameter na tatanggap ng value.
#return num ** 4 — ibinabalik ang square ng number.


#What Is a Lambda Function?
#Ang lambda function ay mas maikling paraan para gumawa ng function.
lambda num: num ** 2
#one expression lang


#Using Lambda with filter()
#Dito magiging useful ang lambda function, lalo na sa mga higher-order functions tulad ng filter() at map().]
#Ang higher-order function ay function na tumatanggap ng ibang function bilang argument.
numbers = [1,2,3,4,5]
even_numbers = list(filter(lambda x: x % 2 ==0, numbers))
print(even_numbers)


#Lambda Functions with map()
#Puwede rin nating gamitin ang lambda sa map().
numbers = [1,2,3,4,5]
square_numbers = list(map(lambda x: x % 2 ==0, numbers))
print(square_numbers)
#filter() — pumipili ng items.
#map() — binabago ang bawat item.


#Quick Comparison
#Simple, one-line function	- lambda
#Function with a name - def
#Function with multiple statements - def
#Complicated calculations - def
#Simple function inside map() - lambda
#Simple condition inside filter() - lambda
