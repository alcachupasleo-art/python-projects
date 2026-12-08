#Ang String Methods & Manipulation sa Python ay tungkol sa paggamit ng mga built-in methods at techniques para basahin, baguhin, ayusin, at kontrolin ang text (string) sa isang program.
#What is string?. Ang String ay isang data type sa Python na ginagamit para mag-store ng text o characters.
name = "Manlalakbay" #name -variable. "Manlalakbay" -string value.
message = "Hello Noob!" #message -variable. "Hello Noob!" -string value.


#ANO ANG STRING METHODS?. Ang String Methods ay mga built-in functions sa Python na ginagamit para gumawa ng operations sa string.
#.upper() – Ginagawang uppercase ang lahat ng letters.
raiden_said = "torn to oblivion!"
print(raiden_said.upper()) #Output: TORN TO OBLIVION!. all letters are capital.

#.lower() – Ginagawang lowercase ang lahat ng letters.
raiden_said = "TORN TO OBLIVION!"
print(raiden_said.lower()) #Output: torn to oblivion!. all letters are turn to small.

#.capitalize() – Ginagawang capital letter ang unang character.
raiden_said = "torn to oblivion!"
print(raiden_said.capitalize()) #Output: Torn ro oblivion!. 

#.replace() – Pinapalitan ang isang text ng ibang text.
raiden_ult = "Inazuma shines eternal"
print(raiden_ult.replace("shines", "shotgun")) #Output: Inazuma shotgun eternal

#.title() -Ginagawang uppercase ang unang letter ng bawat salita.
name = "furina de fontaine"
print(name.title()) #Output: Furina de fontaine. -Useful ito kapag gusto mong gawing title format ang isang sentence o pangalan.

#.strip() -Tinatanggal ang extra spaces sa beginning at ending ng string.
name = "   zhong li   "
print(name.strip()) #Output: zhong li. Tinatanggal ng .strip() ang mga sobrang spaces o specific characters sa unahan at dulo lang ng text, at hindi nito ginagalaw ang nasa gitna.

#.find() -Hinahanap ang position o index ng isang character o word sa string.
text = "Hello Raiden"
print(text.find("Raiden")) #Output: 6. kapag hindi nakita ang text, magre-return ito sa -1.
#lagi nag-sstart sa zero ang index.

#.count() -Binibilang kung ilang beses lumalabas ang isang character o word sa string.
name = "Arlicchino"
print(name.count("c")) #Output: 2. si "Arlicchino" ay may tatlong c.

#.startswith() -Chine-check kung ang string ay nagsisimula sa isang specific character o word.
text = "Hello World!"
print(text.startswith("Hello")) #Output: True. Chine-check kung nag-sstart ang text sa "Hello"
#Dahil Oo, ang result ay True.
text = "Hello world!"
print(text.startswith("Raiden")) #Output: False. kase hindi nagsisimula sa Raiden ang value.

#.endswith() -Chine-check kung ang string ay nagtatapos sa isang specific character o word.
filename = "burat ni zhongli"
print(filename.endswith("zhongli")) #Output: True. Chine-check kung nagtatapos ang filename sa zhongli.
#Dahil oo, True ang result.


#STRING MANIPULATION 
#Ang String Manipulation ay proseso ng pag-manipulate o pag-modify ng strings para makuha ang gusto mong resulta.
first_name = "furina"
last_name = "\tde fontaine" #naglagay ako tab escape ng hindi mag dikit ang furina at de.
full_name = first_name.capitalize() + last_name.capitalize() #gumamit ng .capitalize para gawing cap ang first letter.
# Ang + – para pagsamahin ang dalawang strings.
print(full_name) #para i-store ang resulting string.

titi = "ni childe"
