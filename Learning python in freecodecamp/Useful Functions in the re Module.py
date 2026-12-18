#Ang re module ay ginagamit para maghanap, mag-check, kumuha, at magpalit ng specific patterns sa isang string.
#re.match() – Check sa simula ng string
#Hinahanap nito kung ang pattern ay nasa pinaka-unang bahagi ng string.
import re
print(re.match(r'\d+', '160 primo')) #Match object
print(re.match(r'\d+', 'primo 160')) #None