#Ang Special Sequences ay mga combination ng backslash (\) at isang letra na may special na kahulugan sa Regular Expressions.  
#Para silang mga shortcut na ginagamit para maghanap ng partikular na uri ng character sa isang text.
#\d = Any digit (anumang numero mula 0 hanggang 9).
import re
text = "My age is 6000"
result = re.findall(r"\d", text)
print(result)
#\d -hinahanap ang mga digits.
#6,0,0,0 ang mga num nakita sa string
#r"\d" -raw string para hindi ma-interpret agad ng python ang backlash.

#\w -ay nangangahulugang Word Character.
#Ibig sabihin, hinahanap nito ang:
# Letters: A-Z at a-z
# Numbers: 0-9
# Underscore: _
import re
text = "Hello_Raiden6000!"
result = re.findall(r"\w", text)
print(result)
#Bakit di kasam ang !?.
#Dahil ang exclaimation mark(!) ay hindi kabilang sa word chara.

#\s -ay nangangahulugang Whitespace Character.
#Ibig sabihin, hinahanap nito ang mga character na ginagamit para magkaroon ng pagitan o spacing sa isang text.
import re
text = "HEllo World\nPython"
result = re.findall(r"\s", text)
print(result) #Output: [' ', '\n']

#\D -ay nangangahulugang Not a Digit.
#Ibig sabihin, hinahanap nito ang lahat ng character na hindi numero mula 0 hanggang 9.
import re
text = "Hello123 World456!"
result = re.findall(r"\D", text)
print(result)
#Hello – kasama dahil letters ang mga ito.
#123 – hindi kasama dahil digits ang mga ito.
#– kasama dahil space ito.
#World – kasama dahil letters ang mga ito.
#456 – hindi kasama dahil digits ang mga ito.
#! – kasama dahil hindi ito numero.

#\W -ay nangangahulugang Not a Word Character.#

#Ibig sabihin, hinahanap nito ang lahat ng character na hindi kabilang sa:
# Letters (A-Z, a-z)
# Numbers (0-9)
# Underscore (_)
import re
text = "Hello_123 Raiden!"
result = re.findall(r"\W", text)
print(result) #Output: [' ', '!']
#Bakit space at exclamation mark (!) lang ang lumabas?
# Hello – hindi kasama dahil letters ang mga ito.
# _ – hindi kasama dahil valid word character ito.
# 123 – hindi kasama dahil numbers ang mga ito.
# – kasama dahil hindi ito word character.
# World – hindi kasama dahil letters ang mga ito.
# ! – kasama dahil symbol ito.

#\S -ay nangangahulugang Not a Whitespace Character.
#Ibig sabihin, hinahanap nito ang lahat ng character na hindi whitespace.
#Kabilang dito ang:
#Letters (A-Z, a-z)
#Numbers (0-9)
#Symbols (!, @, #)
#Underscore (_)
import re
text = "Hello Raiden 123!"
result = re.findall(r"\S", text)
print(result) #Output: ['H', 'e', 'l', 'l', 'o', 'R', 'a', 'i', 'd', 'e', 'n', '1', '2', '3', '!']