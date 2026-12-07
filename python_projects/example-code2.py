# Common list Methods in Python
# append() - adds an element to the end of the list
# extend() - adds all elements of a list to another list  
# insert() - inserts an element at the specified position
# remove() - removes the first item with the specified value
# pop() - removes the element at the specified position
# clear() - removes all the elements from the list
# index() - returns the index of the first element with the specified value
# count() - returns the number of elements with the specified value
# sort() - sorts the list
# reverse() - reverses the order of the list
# copy() - returns a copy of the list


# APPEND()
# Mag-dadagdag ng elemento sa dulo ng list
# No need na maglagay ng index, automatic na ilalagay sa dulo ng list
numbers = [10, 20, 30, 40, 50]
numbers.append(60)
print(numbers)
# Output: [10,20,30,40,50,60]

# EXTEND()
# Magdadagdag ng lahat ng elemento ng isang list sa isa pang list
#add multiple items to the end of the list
numbers = [10, 20, 30, 40, 50]
numbers.extend([60, 70, 80,90,100])
print(numbers)


# INSERT()
# Mag-iinsert ng elemento sa tinukoy na posisyon
# Maglagay ng index at value na gusto mong idagdag sa list
numbers = [10, 20, 30, 40, 50]
numbers.insert(2, 25)
print(numbers)

# REMOVE()
# Mag-aalis ng unang item na may tinukoy na value
# Maglagay ng value na gusto mong alisin sa list
# important: Isang occurrence lang ng value ang aalisin, kung may duplicate values sa list, aalisin lang ang una
numbers = [10, 20, 30, 40, 50, 50, 50]
numbers.remove(50)
print(numbers)

# POP()
# Mag-aalis ng elemento sa tinukoy na posisyon 
# Maglagay ng index na gusto mong alisin sa list
numbers = [10, 20, 30, 40, 50]
numbers.pop(2)
print(numbers)
#paano kung walang index na ilalagay sa pop() method?
# Kapag walang index na inilagay sa pop() method, aalisin nito ang huling elemento sa list
numbers = [10, 20, 30, 40, 50]
numbers.pop()
print(numbers)
#pinagkaiba ng remove() at pop() method
# Ang remove() method ay nag-aalis ng unang item na may tinukoy na value,   
# habang ang pop() method ay nag-aalis ng elemento sa tinukoy na posisyon o sa huling elemento kung walang index na inilagay.
# Ang pop() ay nag-rereturn ng value ng elemento na inalis, habang ang remove() ay walang return value.

#CLEAR()
# Mag-aalis ng lahat ng elemento sa list
numbers = [10, 20, 30, 40, 50]
numbers.clear()
print(numbers)
#[]: Meaning empty list, walang laman ang list

#SORT()
# Mag-aayos ng list sa ascending order
numbers = [2,5,3,4,1,6,8,9,7,10]
numbers.sort()  
print(numbers)
# Inaayos ng sort() method ang numbers list sa ascending order, mula sa pinakamababa hanggang sa pinakamataas na value.
# ito ay tinatawag na ascending order, kung gusto mo naman ng descending order, maglagay ng reverse=True sa loob ng sort() method
numbers = [2,5,3,4,1,6,8,9,7,10]
numbers.sort(reverse=True)
print(numbers)
# Inaayos ng sort() method ang numbers list sa descending order, mula sa pinakamataas hanggang sa pinakamababa na value.

#REVERSE()
# Magbabaliktad ng order ng list
# para baliktarin ang  pagkakasunod-sunod ng mga elemento sa list
numbers = [10,9,8,7,6,5,4,3,2,1]
numbers.reverse()
print(numbers)
# sort() = inaayos ang elements ayon sa value 
# reverse() = binabaliktad lang ang current order ng elements sa list, hindi ito nag-aayos ayon sa value

#INDEX()
programming_languages = ['Python', 'Java', 'RUST', 'C++']
index = programming_languages.index('Java')
print(index)
# ginagamit para  malaman kung saang index matatagpuan ang isang specific list



# Practice Code
Prutas = ['mansanas', 'saging', 'ubas']

Prutas.append('bayabas')
print(Prutas)

Prutas.remove('ubas')
print(Prutas)

Prutas.sort()
print(Prutas)

print(Prutas.index('saging'))

#TUPLE  
# what is tuple
# Ang tuple ay isang python data type na ginagamit para mag-store ng a lot of values in a one ordered sequence.
malibog = ('Rene', 25, 'malobo sa kanto')
print(malibog)
#PEMINER: Ang comma(,) talaga ang gumagawa ng tuple. optional lang parentheses() sa ilang scenario.

#how to create tuple with 1 element?
#kapag isang  value lang ang laman ng tuple, need ng trailing comma.
titi_ni_rene = (2,)
print( titi_ni_rene)
#Without comma
titi_ni_rene = (2)
print(titi_ni_rene)
#this is not a tuple, this is a integer

#Mutable - pwedeng baguhin ang laman pagtapos gawin
Prutas = ['mansanas', 'ubas']
Prutas[0] = 'saging'
print(Prutas)

#accsessing tuple elements
titi_ni_rene = ('rene', 25, 'malibog sa kanto')
print(titi_ni_rene[1])

#Using tuple() contructor
titi_ni_rene = 'rene'
print(tuple(titi_ni_rene))
#Bakit naging individual letters?
#Dahil ang string ay isang iterable. Ibig sabihin, puwede itong basahin nang paisa-isa ang bawat character.

#checking if an element is in a tuple()
rene = ('mama', 'mamaa', 'mamaaa')
print('mama'in rene)
print('baterbornia' in rene)

#Unpacking values from a tuple()
developer = ('rene', 25, 'python developer')
name, age, job = developer
print(name)
print(age)
print(job)

#Using the asterisk (*) operator
#kung gusto mong icollect ang remaining elements, gamitin ang *
developer = ('rene', 25, 'python developer')
name,*rest = developer
print(name)
print(rest)
