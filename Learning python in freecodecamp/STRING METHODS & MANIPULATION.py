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



#STRING MANIPULATION 
#Ang String Manipulation ay proseso ng pag-manipulate o pag-modify ng strings para makuha ang gusto mong resulta.
first_name = "furina"
last_name = "\tde fontaine" #naglagay ako tab escape ng hindi mag dikit ang furina at de.
full_name = first_name.capitalize() + last_name.capitalize() #gumamit ng .capitalize para gawing cap ang first letter.
# Ang + – para pagsamahin ang dalawang strings.
print(full_name) #para i-store ang resulting string.