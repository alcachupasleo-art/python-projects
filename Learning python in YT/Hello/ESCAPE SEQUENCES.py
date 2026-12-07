print("Hello, World!")
print(1+1)
# Ang print ay isang built-in function sa Python na ginagamit upang magpakita ng output sa console.
# Bakit mahalaga ang print function? Ang print function ay mahalaga dahil ito ay nagbibigay-daan sa mga programmer na makita ang resulta ng kanilang code, mag-debug ng mga error, at magpakita ng impormasyon sa user. Sa pamamagitan ng paggamit ng print, mas madali nating maunawaan kung paano gumagana ang ating programa at kung ano ang nangyayari sa loob nito.
#always gumamit ng  double qoutes sa print function para sa consistency at readability ng code.


#STR(string)
print("Hello again, World!")
# Ang str(string) ay isang data na ginagamit para mag-imbak ng mga words, letters, senteces, o anumang uri ng text.
print("I am learning python")
print(100 + 23)
#kapag nilagyan natin ng double quotes ang 100 at 23, magiging string na lang ito at hindi na maipapakita ang tamang sagot ng 100 + 23.

#Utilize multi-line
print("""Hello World!, I am currrently Learning python.
    I am enjoying it so far. I am learning a lot of things about python programming language. 
    I am excited to learn more about python and its applications in the future.""")
# to solve the problem of writing long sentences in a single line, we can use triple quotes to write multi-line strings.



#ESCAPE SEQUENCES

# Ang \n meaning ay New Line.
#\n ito ay ginagamit para maglagay ng new line sa string.
print("Hello World!\nI currntly learning pthon.\nI am enjoying this so far.\nI learned a lot of things about python.")
print("Helllo\nRaiden\nWelcome to philippines")
#\t	Tab o dagdag na space
#\\	Backslash (\)
#\"	Double quotation mark
#\'	Single quotation mark
#REMINDER: Ito ang tinatawag na Escape Sequences sa python

#\t ay tinatawag na Tab Escape Sequence.
#Ginagamit ito para maglagay ng horizontal spacing o tab space sa pagitan ng mga text.
#Samantalang ang \n ay ginagamit para lumipat sa bagong linya.
print("Hello\tWorld!")
#pwede mo silang pag-samahin \n and \t
print("Python Learning Identity")
print("\tName: Raiden")
print("\tAge: 6000")
print("\tCountry Inazuma")

#\\ ay tinatawag na Backslash Escape Sequence.
#Ginagamit ito para magpakita ng literal na backslash (\) sa output.
print("Hello\\Raiden") #Bakit naging isang \ lang?. Dahil ang \\ ay nangangahulugang mag-print ng isang literal na backslash.
print("E:\\Python\\python-project\\Learning python in YT\Hello\Hello.py")
#Why is so important of this \\ in python?
#Sa Python, may espesyal na kahulugan ang backslash (\).

#\" ay tinatawag na Double Quote Escape Sequence.
#Ginagamit ito para magpakita ng double quotation marks (") sa loob ng isang String.
print("Hello \"Raiden\"") #lumabas ang double quotation marks sa paligid ng salitang Python.
#why you need a double quote escape sequence?.
#Halimbawa, gusto mong mag-print ng sentence na may quotation marks:
print("She said, \"Hello Tabibito and Paimon\"")
#Ginagamit ang \" para hindi mapagkamalan ng Python na doon nagtatapos ang String.

#\' ay tinatawag na Single Quote Escape Sequence.
#Ginagamit ito para magpakita ng literal na single quotation mark (') sa loob ng isang String.
print('It\'s so beatiful day Raiden') #Mapapansin mo na lumabas ang apostrophe (') sa salitang It's.
#Why you need \'?.
#Halimbawa, gumagamit ka ng single quotation marks para sa String:
print('I\'m learning Python')
#Kung hindi mo gagamitin ang \', maaaring mapagkamalan ng Python ang apostrophe bilang pagtatapos ng String.
#Hindi mo palaging kailangang gumamit ng escape sequence. Puwede mong gamitin ang magkaibang quotation marks:
print("It's so beatiful!")
print('She said, "Hello"')