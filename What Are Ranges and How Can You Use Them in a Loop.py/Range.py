#Ang range() function ay ginagamit para gumawa ng sunod-sunod na mga whole numbers (integers).
#Example gusto mong mag-print ng numbers from 0 hanggang 4. Instead of writing print() five times, you can use range() with a for loop.
for num in range(10):
    print(num)
# range(5) = gumawa ng numbers mula 0 hanggang 4.
# num = variable na pansamantalang naglalaman ng bawat number.
# print(num) = ipapakita ang bawat number.

#Understanding the three arguments of range()
#May tatlong possible arguments ang range(): - range(start, stop, step)
for num in range(1, 5):
    print(num)


#C. range(start, stop, step)
#Paano kung gusto mong mag-print ng even numbers lang?
#Bakit 10 ang stop? Dahil hindi kasama ang stop number. Ginamit ang 10 para maisama ang 9.
#Hindi puwede ang decimal numbers sa range().
for num in range(2,10,2):
    print(num)


#How to count backward using negative step
#Puwede ring gamitin ang range() para mag-count backward.
#bat negative 10
#Dahil gusto nating magbawas ng 10 sa bawat ikot.
#sequence: 40 → 30 → 20 → 10 → 0
for num in range(40, 0, -10):
    print(num)


#How to convert range() into a list
#Paano kung gusto mong gawing list ang sequence na ginawa ng range()?
#Gamitin ang list() constructor.
numero = list(range(2,11,2))
print(numero)
#Bakit useful ito?
#- .append() – magdagdag ng item.
#.remove() – magtanggal ng item.
#.pop() – magtanggal ng item gamit ang index o sa dulo.
#.sort() – ayusin ang order ng items.