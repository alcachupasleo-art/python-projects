#Library and module 
# Library -collection ng reusable code.
# Module -python file na naglalaman ng code tulad ng functions, classes at variables
# Import -paraan para magamit ang code mula sa isng module.
#Halimbawa, gusto mong kumuha ng square root ng isang number. Hindi mo na kailangang gumawa ng sarili mong square root function dahil may math module na ang Python.


#Python Standard Library -ay collection ng modules na kasama na sa Python installation.
#math(Mathematical operation), random(Random numbers), Datetime(date at time), re(Regular expression), os(Operating system operations)
#Halimbawa, kung gusto mong mag-generate ng random number, puwede mong gamitin ang random module


#Importing a Module -Para magamit ang module, kailangan mong i-import ito.
import math
print(math.sqrt(36))
#import math – ini-import ang math module.
#math – pangalan ng module.
#.sqrt() – function para kumuha ng square root.
#36 – number na gusto nating kunan ng square root.
#Ano ang Dot Notation?. -ang paggamit ng dot (.) para ma-access ang function o variable sa loob ng module.
#math.sqrt(36)
#madule_name.funstion_name()


#Importing with an Alias (as) -Puwede mong palitan ang pangalan ng module gamit ang as.
import math as odette
print(odette.sqrt(36))
#Dito, m na ang ginagamit natin sa halip na math.
#Para mas maikli ang pangalan.
#Para maiwasan ang naming conflicts.
#Para mas convenient gamitin ang module.


#Importing Specific Functions -Hindi mo kailangang i-import ang buong module kung isa o dalawang functions lang ang kailangan mo.
from math import sqrt
print(sqrt(36))
#hindi na need ang math sqrt().
#Dahil direktang in-import natin ang sqrt() function.

#Importing Multiple Functions
#Puwede kang mag-import ng maraming functions nang sabay.
from math import radians, sin, cos
angle = 40
angle_radians = radians(angle)
print(sin(angle_radians))
print(cos(angle_radians))
#Paliwanag ng functions:
#radians()	Convert degrees to radians
#sin()	Kunin ang sine
#cos()	Kunin ang cosine


#Importing with an Alias for Functions -Puwede ring lagyan ng alias ang specific functions.
from math import sqrt as square_root
print(square_root(36))


#Importing Everything (*)
#from math import *  Ibig sabihin, ini-import nito ang lahat ng public names na inilalantad ng module.
from math import *
print(sqrt(36))
print(pow(5, 2))
print(exp(1))
#Not recommended sa karamihan ng projects. -Dahil puwedeng magkaroon ng naming conflicts at mahirap malaman kung saan nanggaling ang isang function.
#mas ok gamitin. -import math or form math import sqrt.


#Importing Constants