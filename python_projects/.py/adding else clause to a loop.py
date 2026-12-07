#ADDING AN ELSE CLAUSE TO A LOOP
# Puwedeng gumamit ng else sa for at while loops.
# Ang else block ay tatakbo kapag normal na natapos ang loop at hindi ito natigil dahil sa break.

salita = ['puta', 'titi', 'gaga', 'dang', 'ehh']

for mga_salita in salita:
    for letra in mga_salita:
        if letra.lower() in 'aeiou':
            print(f"'{mga_salita}' contains the vowel '{letra}'")
            break

    else:
        print(f"'{mga_salita}' has no vowels")
