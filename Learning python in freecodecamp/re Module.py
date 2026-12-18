#re.match() – Hanapin sa simula ng string
#Ang re.match() ay naghahanap ng pattern sa pinakaunahan lamang ng string.
import re
print(re.match(r'\d+', '120 primogems')) #Match object
print(re.match('r\d+', 'primogems 120')) #None
#\d+ – naghahanap ng isa o higit pang digits.
#'120 promogems' – nagsisimula sa 42, kaya may match.
#'primogems: 120' – nagsisimula sa letters, kaya walang match.

#re.fullmatch() – I-check ang buong string
# Ang re.fullmatch() ay ginagamit kapag gusto mong siguraduhin na ang buong string ay sumusunod sa pattern.
# import re
print(re.fullmatch(r'\d+:\d+', '7:30am')) #Output: None
print(re.fullmatch(r'\d+:\d+', '7:30')) #Output: Match object
#Ang \d+:\d+ ay nangangahulugang:
#\d+ – isa o higit pang digits.
#: – colon.
#\d+ – isa o higit pang digits.
#Kaya ang expected format ay parang oras na 7:30.
#Bakit None ang 7:30am?.
#Dahil may extra characters na pm. Hindi tugma ang buong string sa pattern.


#Real-life example: Kunwari gumagawa ka ng program na nagva-validate ng time input.
import re
time = input('Enter time (HH:HH): ')
if re.fullmatch(r'\d+:\d+', time):
    print('Valid time format!')
else:
    print('Invald time format!')

#re.findall() – Hanapin lahat ng matches.
#Ang re.findall() ay ginagamit kapag gusto mong makuha lahat ng matches sa isang string
import re
menu = '            '