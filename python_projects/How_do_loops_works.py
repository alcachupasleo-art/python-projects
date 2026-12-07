# What is loop - ang loop ay ginagamit pora paulit-ulit mag run ang isang block of code.
# There are two main loops in Python: #for loop and while loop
# Ang for loop ay ginagamit para dumaan sa bawat item ng isang iterable, tulad ng list, tuple, o string.
mama = ['rene', 'walang kanin busing', 'huu ulu', 'nigha', 'kalawang']
for titi in mama:
    print(titi)

# Looping Through Other Iterables
# Hindi lang list ang puwedeng gamitin sa for loop. Puwede rin ang string.
for char in 'Gatas':
    print(char)

# Nesting for Loops
# Ang nested loop ay loop sa loob ng isa pang loop.
mga_inumin = ['coffee', 'gatas']
maasim = ['kiki ni indya', 'kili-kili', 'singit']

for basa in mga_inumin:
    for amoy in maasim: 
        print(basa, amoy)
# Outer loop - for basa in mga_inumin
# inner loop - for amoy in maasim
# Ang outer loop ay unang kukuha ng coffee
# Pagkatapos, tatakbo ang inner loop para sa lahat ng amoy: 
# Kapag natapos ang inner loop, lilipat ang outer loop sa gatas
# Uulitin naman ng inner loop ang lahat:


#Using while Loops
# Ang while loop ay ginagamit para ulitin ang code hangga't True ang condition.
# Kapag naging False ang condition, titigil ang loop.

secret_wife = 2
bisita = 0 

while bisita != secret_wife:
    bisita = int(input('hulaan kung ilan (1-5):'))

    if bisita != secret_wife:
        print('huli kayo!')

print('paktay')


#USING BREAK AND CONTINUE
developer_names = ['rene', 'jeo', 'porman']
for developer in developer_names:
    if developer == 'cong':
        break
    
    print(developer)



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
