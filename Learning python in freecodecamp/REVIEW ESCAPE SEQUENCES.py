#\n -Newline
print("Hello World!. I,m furina")
print("Hello\nWorld!.\nI,m\nfurina")
#Reminder: Ang \n ay hindi ordinary letter n. Isa itong special character na nagsasabi sa python na lumipat sa next line.
name = "Arlicchino"
age = 28

print("Name:\n", name)
print("Age:\n", age)


#\t -Tab -Ginagamit ito para maglagay ng horizontal tab o dagdag na (space) sa pagitan ng mga text.
#Space/indentation
# Without \t:
print("Name:Arlicchino")
print("Age:28")
#With \t:
print("Name:\tArlicchino")
print("Age:\t28")


#Multiple \t:
print("Name\tAge\tAddress")
print("Arlicchino\t28\tFontaine")
#Useful ito kapag gusto mong ayusin ang text na parang table.


#\\ -Backslash
#backslash (\) ay ginagamit para sa special characters tulad ng \n at \t.
#Kaya kung gusto mong mag-print ng mismong backslash, kailangan mong gumamit ng dalawang backslash (\\).
print ("Hello\\Arlicchino") #Output: Hello]Arlicchino
#ex:
print("C:\\User\\Manlalakbay") #Useful ito kapag nagpapakita ka ng Windows file paths.


#\' -Single quote Ginagamit ito kapag gusto mong mag-display ng single quotation mark (') sa loob ng isang String.
#Ex gustmo mag-print ng sentence. (I'm learning Python)
print('I\'m learning python') #Output: I'm learning python.
print('It\'s a beatiful place!') #Output: It's a beatiful place!.
#Reminder: Hindi mo na kailangang gumamit ng \' kung double quotes ang ginamit mo sa String.
print("I'm Arlicchino ")


#\" Double quote -Ginagamit ito kapag gusto mong mag-display ng double quotation mark (") sa loob ng isang String
#Why you need \"?. -Halimbawa, gusto mong mag-print ng sentence na may double quotes sa loob:
print("She said\"Hello\" to me") #Ouput: She said "Hello" to me.
print("my favorite food is \"KIFFY\"") #Output: My favorite food is KIFFY.
#Reminder: Kung single quotes ang ginamit mo sa String, hindi mo na kailangang i-escape ang double quotes.
print('she said "Fuck" to me') #Output: she said "Fuck" to me.
