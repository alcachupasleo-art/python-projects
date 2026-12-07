#four main topics
#List Comprehension – gumawa ng bagong list gamit ang isang line of code.
#filter() – pumili ng specific items mula sa isang list.
#map() – baguhin o i-transform ang bawat item sa isang list.
#sum() – kunin ang total ng numbers sa isang list.


#Part 1. Review: Using a for Loop to Create a List
#Normal list
even_numbers = []
for num in range(21):
    if num % 2 == 0:
        even_numbers.append(num)
print(even_numbers)
#bat empry list?
#dito ilalagay ang mga even numbers na makikita natin habang tumatakbo ang loop.

#Step 2: Loop through numbers
#for num in range(21):
#range(21) ay nagbibigay ng numbers mula 0 hanggang 20.
#Ang num ay variable na naglalaman ng current number sa bawat ikot.

#Step 3: Check if the number is even
#if num % 2 == 0:
#Dito ginagamit ang modulo operator %
#modulo operator ay kumukuha ng remainder o natitirang value pagkatapos ng division.



#Step 4: Add the even numbers
even_numbers.append(num)
#Kapag even ang number, idinadagdag ito sa even_numbers list gamit ang .append().
#print(even_numbers)