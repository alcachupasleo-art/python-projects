#What is set?. -Ang Set ay collection ng unique values.
numbers = {1,2,3,3,4,4,5}
print(numbers)
#kahit dalawang beses lumitaw ang 3 at 4, tig-iisa lang ang naka-store.
#Characteristics ng Set:
#- No duplicate values.
#- Mutable – puwedeng magdagdag at magtanggal.
#- Unordered – walang guaranteed na specific order.
#- Walang index – hindi puwedeng gumamit ng numbers[0].
#- Puwedeng mag-store ng numbers, strings, at tuples na valid na hashable.


#Creating a Set. -Gumamit tayo ng curly braces {}.
debt = {100,199,99,9}
print(debt)
#Importanteng tandaan: Empty Set

#May pagkakaiba ang {} at set().
empty_set = set()
empty_dictionary ={}
print(type(empty_set))
print(type(empty_dictionary))
#Dahil kapag gumamit ka ng {} na walang laman, automatic na Dictionary ang gagawin ng Python.
#Kaya gamitin ang set() kapag gusto mong gumawa ng empty Set.
numbers = {1,2,3,4,5,}
numbers.add(6)
print(numbers)
#Paano kung duplicate ang idadagdag?
#Walang pagbabago dahil mayroon nang 5 sa Set.
#Tandaan: .add() = magdagdag ng isang element.


#Removing Elements from a Set. -May dalawang common methods para magtanggal.
#.remove
numbers = {1,2,3,4,5}
numbers.remove(2)
print(numbers)
#Kapag hindi existing ang element, magkakaroon ng KeyError.

#.discard()
numbers.discard(10)
print(numbers)
#Walang error kahit hindi existing ang 10.
#remove() Error(keyError)
#discard() walang error

#.clear -Burahin ang lahat ng elements.
numbers.clear()
print(numbers)


#Comparing Sets -Dito na papasok ang mathematical operations ng Set.
set_ko = {1,2,3,4,5}
set_mo = {2,3,4,6}
#.issubset()
#Tinitingnan kung lahat ng elements ng isang Set ay nasa kabilang Set.
print(set_mo.issubset(set_ko))
#bakit False?. kase ang 6 ay ala sa set_ko


#set Operators. -Ito ang pinakaimportanteng part ng lesson. May apat na mathematical operations na kailangan mong tandaan.
#Union |. -Pinagsasama ang lahat ng unique elements mula sa dalawang Sets.
print(set_ko | set_mo)
#Union = lahat ng unique values. set_ko 1,2,3,4,5. set_mo 2,3,4,6. 1,2,3,4,5,6

#Intersection &. = Kinukuha lang ang common elements o values na pareho sa dalawang Sets.
print(set_ko & set_mo)
#Intersection = common values.

#Difference -. -Kinukuha ang elements na nasa first Set pero wala sa second Set.
print(set_mo - set_ko) #baliktarin ang value.
#Pansinin: ang 1 at 5 ay nasa my_set pero wala sa your_set.

#Symmetric Difference ^ -Kinukuha ang elements na nasa isa sa dalawang Sets pero hindi sa pareho.
print(set_mo ^ set_ko )


#Compound Assignment Operator -Puwede mong pagsamahin ang operation at assignment.
my_set = {1,2,3,4,5}
your_set = {2,3,4,6}
my_set -= your_set
print(my_set)

#Checking if an elements is in a set -Gamitin ang in operator para malaman kung existing ang isang value.
numbers = {1,2,3,4,5}
print(5 in numbers)
print(10 in numbers)
#true = existing value
#false = hindi existing value
