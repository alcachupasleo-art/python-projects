#Part 1. Tracking the Index of a for Loop
languages = ['tagalog', 'bisaya', 'ilonggo', 'kapangpangan']
for language in languages:
    print(language)
#pano malaman kung pang-ilang item ang bawat language
#index - position o lokasyon ng isang item sa isang list. lage nag nag sstart sa 0


#Part 2. Using a manual index variable.
language = ['tagalog', 'bisaya', 'ilonggo', 'kapangpangan']
index = 0
for language in languages:
    print(f'index {index} and language {language}')
    index += 1
#Iikot ang loop sa bawat language sa list.


#Part 3. Using the enumerate() Function
#enumerate() function ay automatic na nagta-track ng index ng bawat item sa isang iterable, tulad ng list.
#Hindi mo na kailangang gumawa ng sariling index variable at magdagdag ng 1 manually.
language = ['tagalog', 'bisaya', 'ilonggo', 'kapangpangan']
for index, language in enumerate(languages):
    print(f'index {index} and language {language}')
#matic nitong pinagsasama ang index at value ng bawat item.
language = ['tagalog', 'bisaya', 'ilonggo', 'kapangpangan']
print(list (enumerate(languages)))
#may mga parentheses () sa bawat pair.
#this is tuple
#Optional start argument
#default 0 starting
#gusto mong magsimula sa 1
languages = ['tagalog', 'bisaya', 'ilonggo', 'kapangpangan']
for index, language in enumerate(languages, 1):
    print(f'Index {index} and language {language}')


#Part 4. Using the zip() Function
#Ang zip() function ay ginagamit para pagsamahin ang dalawa o higit pang lists nang sabay-sabay, base sa kanilang pagkakasunod-sunod.
#example meron ka 2 list na gusto mo paghiwalayin
manggagawa = ['rene', 'cong', 'nanay ni rene', 'papa']
ids = [1,2,3,4]
#unang list ay naglalaman ng pangalan ng developers.
#pangalawang list naman ay naglalaman ng kanilang ID numbers.
#para pagsamahin ang 2 list ID at mga pangalan ng mangagawa
manggagawa = ['rene', 'cong', 'nanay ni rene', 'papa']
ids = [1,2,3,4]
print(list(zip(manggagawa, ids)))
#Pinagsasama ng zip() ang corresponding items o magkatapat na items ng dalawang lists.
#Tandaan: Ang zip() ay hindi basta pinagdidikit ang dalawang lists. Pinagtatapat nito ang items ayon sa kanilang position


#Example 2: Using zip() with a for loop
manggagawa = ['rene', 'cong', 'nanay ni rene', 'papa']
ids = [1,2,3,4]
for name, laborer_id in zip(manggagawa, ids):
    print(f'name {name}')
    print(f'ID: {laborer_id}')



#Step 3: Unpack the tuples
pangalan = ['rene', 'titi', 'johny']
ids = [100, 101]
print(list(zip(pangalan, ids)))
#bakit huminto?. - ang zip() ay humihinto kapag naubos ang pinakamaiikling iterable.
#Kaya kahit may tatlong pangalan, dalawa lang ang pairs dahil dalawa lang ang IDs.



#Part 5. Difference Between enumerate() and zip()
#enumerate()	Kunin ang index at value	(0, 'Spanish')
#zip()	Pagsamahin ang multiple lists	('Leo', 101)
#enumerate() = One list + automatic index.
#zip() = Two or more lists + combine corresponding items.



#Part 6. Summary and important concepts
#index	Position ng item sa list
#enumerate()	Automatic na nagta-track ng index
#zip()	Pinagsasama ang multiple iterables
#tuple	Collection ng values na nasa parentheses
#unpacking	Paghahati ng values sa individual variables
#list()	Converts an iterable into a list