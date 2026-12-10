#Ang Special Sequences ay mga combination ng backslash (\) at isang letra na may espesyal na kahulugan sa Regular Expressions.  
#Para silang mga shortcut na ginagamit para maghanap ng partikular na uri ng character sa isang text.
#\d = Any digit (anumang numero mula 0 hanggang 9).
import re
text = "My age is 6000"
result = re.findall(r"\d", text)
print(result)