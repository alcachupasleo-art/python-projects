#Python Lists
# list ay collection ng maraming values sa iisang variable.
mga_bayan = ['san miguel', 'san ildefonso', 'san rafael', 'baliwag']
print(mga_bayan[0])
print(mga_bayan[1])
print(mga_bayan[2])
print(mga_bayan[3])
print(mga_bayan[-1])


#List mutability
# Ang list ay mutable, ibig sabihin puwedeng baguhin ang laman nito.
programming_languages = ['python', 'Java', 'C++']
programming_languages[0] = 'JavaScript'
print(programming_languages)


#Important list methods
#.extend()	Magdagdag ng maraming items
#.insert()	Magdagdag sa specific index
#.remove()	Magtanggal gamit ang value
#.pop()	Magtanggal gamit ang index at ibalik ang item
#.clear()	Burahin lahat
#.sort()	I-sort ang original list
#.reverse()	Baliktarin ang original list
#.index()	Hanapin ang index ng item


#Important difference: append() vs extend()
numbers = [1,2,3,4,5]
numbers.append([6,7])
print(numbers)
# naka-separate ang inadd na list


#Tuples in Python
# ang tuple ay same list dahil collection din ito ng values.
# Big difference ng tuple ay immutable.
developer = ('Raiden', 6000, 'Python Developer')
# Hinde pede palitan ang element pagtapos syang gawin.
#developer[0] = 'Arlecchino'
#TypeError ang Output


#List vs Tuple      list      Tuple
# Syntax             []         ()
# Ordered            yes        yes
# Mutable            yes        No
# Can contain mixed type: yes   yes
#kailan gagamitin?
# List: kapag kailangan mong madagdag, magtanggal, o mag-update ng values.
# Tuple: kapag fixed ang collection at hindi mo kailangan baguhin ang elements.


#Tuple Unpacking 
developer = ['Raiden', 6000, 'Python Developer']
name, age, job = developer
print(name)
print(age)
print(job)
# hinati ang tuple values sa 3 variables.

#Simultaneous assignment
#Isa pang useful feature ng tuple unpacking ay pagpapalitan ng values.
una = 100
pangalawa = 200
una, pangalawa = pangalawa, una
print(una)
print(pangalawa)
# no need na temporary variable para mag swap

#Common tuple methods
#count() – bilangin kung ilang beses lumitaw ang value.
#index() – hanapin ang index ng value.
#sorted() – gumawa ng bagong sorted list mula sa tuple.
#Reminder: ang sorted() ay nagbabalik ng list hindi Tuple.


#Loops in Python
# loop ay ginagamit para ulit-ulitin ang isang block of code.
#For loop: Ginagamit kapag gusto mong mag-iterate sa isang sequence gaya ng list, tuple, o string.
languages = ['Rust', 'Java', 'Python']
for language in languages:
    print(language)
#Sa bawat iteration, kinukuha ng language ang isang item mula sa list.


#While loop
# Ginagamit kapag gusto mong ulitin ang code habang True ang condition.
bilang = 1
while bilang <= 5:
    print(bilang)
    bilang += 1
#Important: Kailangan mong i-update ang count. Kung hindi, maaaring magkaroon ng infinite loop
#break vs continue
# Ito ang dalawang statements na nagbabago sa normal execution ng loop.
# BreaK -iniistop ang loop
for num in range(1, 6):
    if num == 3:
        break
    print(num)
# continue – lalaktawan ang current iteration at magpapatuloy sa next iteration.
for num in range(1, 6):
    if num == 3:
        continue
    print(num)

#Loop else
# Ang else ng loop ay mae-execute kapag normal na natapos ang loop at hindi ito tinapos gamit ang break.
for num in range(3):
    print(num)
else: 
    print('Loop finished')


#range() Function
#Ang range() ay ginagamit para gumawa ng sequence ng integers.
# range(start, stop, step)

#Argument	Meaning
#start	Starting number
#stop	Ending limit, hindi kasama
#step	Gaano kalaki ang dagdag o bawas
range(5)
range(1, 6)
range(2, 11, 2)
range(10, 0, -2)


#enumerate() and zip()
#Enumerate() -ginagamit kapag kailangan mo ang index at value ng bawat item.
languages = ['Python', 'Java', 'C++']
for index, language in enumerate(languages):
    print(index, language)


#Zip
#ginagamit kapag want mong mag-loop sa 2 sequences nang sabay
pangalan = ['Raiden', 'Arlecchino', 'Jean']
edad = [6000, 30, 24]
for pangalan, edad in zip(pangalan, edad):
    print(pangalan, edad)
#Tandaan: kapag magkaiba ang haba ng iterables, hanggang sa pinakamaikling iterable lang ang normal na zip().


#List Comprehensions
#list comprehension ay shortcut para gumawa ng bagong list gamit ang loop.
# Normal for loop:
numbers = []
for num in range(1, 6):
    numbers.append(num)
print(numbers)

#With condition
# Ex: even numbers lang ang gusto natin
even_numbers = [num for num in range(11) if num % 2 == 0]
print(even_numbers)
#Tandaan:
#- % – modulo operator, kinukuha ang remainder.
#- num % 2 == 0 – walang remainder kapag hinati sa 2, kaya even


#Iterable Functions
#filter()
#Ginagamit para pumili lang ng elements na pumapasa sa condition.
numero = [1,2,3,4,5,6]
result = list(filter(lambda x: x % 2 == 0, numero))
print(result)

# map() -Ginagamit para mag-apply ng operation sa bawat item.
numero = [1,2,3,4]
result = list(map(lambda x: x * 2, numero))
print(result)

# sum() -Ginagamit para kunin ang total ng numeric values.
numero = [100, 20, 4]
total = sum(numero)
print(total)


#Lambda Functions -Ang lambda ay paraan para gumawa ng simple anonymous function.
#Normal function:
def square(num):
    return num ** 2

#Lambda equivalent:
lambda num: num ** 2
#Ang lambda ay madalas gamitin kasama ng map() at filter().
# map() – transform each item.
# filter() – select items based on a condition.
# lambda – short function na puwedeng gamitin sa loob ng ibang function.
