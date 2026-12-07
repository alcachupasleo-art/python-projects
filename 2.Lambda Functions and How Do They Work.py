#What is a Lambda Function
#Ang lambda function ay isang short, anonymous function.
#Ang anonymous ay nangangahulugang walang declared function name.

#Regular function
def square(num):
    return num ** 2
print(square(4))


#Lambda function
lambda num: num ** 2
#lambda – keyword para gumawa ng lambda function.
#parameter – value na matatanggap ng function.
#expression – computation o operation na ibabalik nito.


#Lambda with filter()
#Ginagamit ito para pumili ng items na pumapasa sa isang condition.
numbers = [1, 2, 3, 4, 5]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)


#Lambda with map()
#filter() = select items.
#map() = transform items.
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x ** 2, numbers))
print(squared_numbers)
#Ang lambda x: x ** 2 ay nagmumultiply ng bawat number sa sarili nito.
#Use lambda: Kapag simple at one-line expression lang ang kailangan.
#Use def: Kapag kailangan ng pangalan, maraming steps, o complicated na logic.


