#What is dictionary?. -ang dictionary ay collecting ng data na naka organize bilang key-value pairs.
# -Key = words na hinahanp mo.
# -Value = meaning ng words

student = {
    'name': 'Raiden',
    'age': '6000',
    'course': 'she cant cook'
}
#Reminder: ang bawat key ay dapat unique.


#Creating a Dictionary
#may 2 paraan para gumawa ng dictionary.
#Method 1: Curly bracket {}
pizza = {
    'name': 'Raiden asshole pizza',
    'price': 999.999,
    'calories': 1000
}
print(pizza)

#Method 2: dict() constructor
pizza = dict([
    ('name', 'Raiden asshole pizza'),
    ('price', 999.999),
    ('calories', 1000)
])
print(pizza)


#Accessing Dictionary Values. -Para makuha ang value, gamitin ang key sa loob ng square brackets [].
student = {
    'name': 'Raiden',
    'age': 6000,
    'course': 'she cant cook'
}

print(student['name'])
print(student['age'])
#Important: Kapag gumamit ka ng key na hindi existing, magkakaroon ng KeyError.


#Updating Dictionary Values. -Puwede mong palitan ang value gamit ang assignment operator =.
student = {
    'name': 'Raiden',
    'age': '30',
}
student['name'] = 'Arlecchino'
print(student)
#Puwede ka ring magdagdag ng bagong key
student['course'] = 'Harbinger'
print(student)


#Important Dictionary Methods. -Ito ang mga methods na kailangan mong maintindihan.
#.get() -kinukuha ang value ng isang key.
student = {
    'name': 'Raiden',
    'age': 6000,
}
print(student.get('name'))
print(student.get('address', 'Not found'))
#Ang advantage ng .get() ay hindi ito magbibigay ng KeyError kapag wala ang key. Puwede kang magbigay ng default value.

#.Keys() -Kinukuha ang lahat ng keys.
print(student.keys())

#.values() -kinukuha ang lahat ng values.
print(student.values())

#.items -kinukuha lahat ng key-value pairs.
print(student.items())

#.clear() -Tinatanggal ang lahat ng items sa dictionary.
student.clear()
print(student)

#.pop() -Tinatanggal ang specified key at ibinabalik ang value nito.
student = {
    'name': 'Raiden',
    'age': 6000,
}
removed = student.pop('age')
print(removed)
print(student)

#.popitem() -Tinatanggal at ibinabalik ang last inserted key-value pair.
student = {
    'name': 'Raiden',
    'age': 6000,
    'course': 'she cant cook'
}

#.update() -Ginagamit para mag-update o magdagdag ng maraming key-value pairs.
student = {
    'name': 'Raiden',
    'age': '6000',
}
student.update({
    'age': 31,
    'course': 'she cant cook'
})
print(student)
#Pinalitan ang age mula 21 naging 22, at nagdagdag ng bagong course.


#Summary: Dictionary Methods
#Method	Purpose
#get()	Kunin ang value
#keys()	Kunin lahat ng keys
#values()	Kunin lahat ng values
#items()	Kunin ang key-value pairs
#clear()	Burahin lahat
#pop()	Tanggalin ang specified key
#popitem()	Tanggalin ang last inserted item
#update()	Mag-update o magdagdag ng items


#Practice TITI
computer = {
    'brand': 'Osus',
    'cpu': 'ryzen 10k para sa kada pilipino sa pinas',
    'gpu': 'RTX 100900',
    'ram': '1B GB'
}
print(computer['cpu'])