developer = 'Leo'
print(list(developer))

number = [1, 2, 3,]
print(len(number))

programming_languages = ['Python', 'JavaScript', 'C++', 'Java']

programming_languages[0] = 'JavaScript'

print(programming_languages)

developer = ['Leo', 21, 'python Developer']
print(developer[1])
print(developer)

programming_languages.append('Python, JavaScript, C++, Java')

print('Rust' in programming_languages)
print('JavaScript'in programming_languages)

developer = ['Leo', 21, ['python', 'Rust', 'C++']]
print(developer[2])

developer = ['Leo', 21, ['python', 'Rust', 'C++']]
print(developer[2][1])

developer = 'Leo', 21, ['Pythom Developer']

name, age, job = developer

print(name)
print(age)
print(job)

developer = 'Leo', 21, ['python Developer']

name, *rest = developer
print(name)
print(rest)

dessert = ['Chocolate', 'Pie', 'Candy', 'Ice Cream', 'Cake', 'Cookies']
print(dessert[2:4])

number = [1,2,3,4,5,6,7,8,9,10]
print(number[1::2])