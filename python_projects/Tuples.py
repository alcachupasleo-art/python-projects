# Immutable ang tuple, hindi pwedeng baguhin ang existing elements. pero pwedeng bilangin, hanapin, at i-sort ang values gamit ang mga methods at functions.

# COUNT() Method
rene = ('ma', 'maa', 'mama', 'mamaa', 'mamaa', 'mamaaa', 'mamaaaa')
print(rene.count('mamaa'))
# Binibilang kung ilang beses naulit ang elements

#Kapag walang hinahanap na value
rene = ('ma', 'maa', 'mama', 'mamaa', 'mamaa', 'mamaaa', 'mamaaaa')
print(rene.count('walang kanin bosing'))
#Output 0 - dahil walang makitang value, count() ay magbabalik sa 0
#at kapag walang argument, ang output ay: TypeError: tuple.count() takes exactly one argument (0 given)
# dahil need ng count() ng 1 argument - ang value na gusto mong bilangin.
#reminder: lagyan ng value.

# INDEX()
# Ginagamit naman ang index() para malaman kung saang index matatagpuan ang isang value.
rene = ('mama', 'walang kanin bosing', 'huu ulul', 'tado')
print(rene.index('tado'))

rene = ('mama', 'walang kanin bosing', 'huu ulul', 'mama', 'tado')
print(rene.index('mama', 2))

#SORTED()
# Ginagamit para ayusin mula sa pinaka-mababa na value to pinakamataas (ascending).
rene = (100,5,6,60,22,1)
print(sorted(rene))
#Important: Tuple ang orig, pero list ang output ng sorted().
rene = (10,2,59,3,1,10,9)
mama_rene = sorted(rene)

print(rene)
print(mama_rene)
#Hindi binago ang sorted() ang orig list, sumawa lang ng new sorted list.

