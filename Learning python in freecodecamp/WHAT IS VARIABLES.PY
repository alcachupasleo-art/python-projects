#Ang Variable ay isang lalagyan (container) na ginagamit para mag-store o mag-imbak ng data o impormasyon.
name = "Arlicchino" # panagalan ng variable. "Arlicchino" -value o data na naka-store.
age = 28 # variable na may value na 28
height = 5.8 # variable na may value 5.8
bank_acc = 892358796 # variable na may value na 892358796

#HOW TO USE VARIABLES?.
# Pwede mong gamitin ang print() para ipakita ang laman ng variable.
name = "Arlicchino"
age = 28
bank_acc = 892358796

print(name)
print(age)
print(bank_acc)
# Mapapansin mo na hindi mo na kailangang ilagay ulit ang "Alex" o 18 sa print(). Variable na ang gagamitin mo.


#TYPES OF VARIABLES (May iba't ibang uri ng data na pwedeng i-store sa variables.)
#str     "Hello"     Text o string
#int       28        Whole number
#float     2.8       Decimal num
#bool     true       True or False

name = "Arlicchino"
age = 28
height = 5.8
DMG = 10000 # common damage per skill
peak_dmg = 879562 # max damage per ulti
is_DPS =True 

print(name)
print(age)
print(height)
print(peak_dmg)
print(bank_acc)
print(is_DPS)


#RULES FOR PUTTING NAMES ON VARIABLES
name = "Arlicchino"
shes_age = 28 #Only have 1 special chara is underscore(_)
pyro1 = "DPS"
#Correct

#123name = "Arlicchino" #starts with a num
#my-name = "Arlicchino" #Contains hyphen
#my age = 28 #Contain space
#Incorrect
#REMINDERS:
# pwede gumamit ng lettets.
# pwede gumamit ng nums, pero hindi sa simula.
#pwde gumamit ng undescore(_)
#Case-sensitive ang python (name at Name ay magkaiba)
#Ex:
name = "Manlalakbay"
NAME = "Tabibito" #This is different variable because this is uppercase.
print(name, NAME)



#PRACTICE CODE
IGN = "Manlalakbay"
ar = 60
game = "Genshin Impact"
main = "Raiden Shogun"
lvl = 90
weap = "engulfing lightning"
weap_lvl = 90

print("Player:", IGN)
print("AR:", ar)
print("Currently playing:", game)
print("Main Character:", main)
print("Character Level:", lvl)
print("Signature Weapon:", weap)
print("Max Weapon level:", weap_lvl)



acc = "In Genshin"
name = "Malalakbay"
uid = 898120845
print("Account = ", acc, "Name = ", name, "Uid = ", uid) 
#Yes Reusable ang mga variables sa python
#Ibig sabihin, once na nag-store ka ng value sa isang variable, puwede mo itong gamitin nang paulit-ulit kahit saan sa iyong code (basta accessible ito sa scope).
name = "Manlalakbay"
print(name)
print(name)
print(name)
print("Name:", name, "Uid:", uid)