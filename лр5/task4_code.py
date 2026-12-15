import re
import json

with open('task4.txt') as file:
    text = file.read()

extensions = json.load(open('extensions.json'))

data_p1 = '[12][0-9]{3}[-/.][0-9]{2}[-/.][0-9]{2}' # год в начале
data_p2 = '[0-9]{2}[-/.][0-9]{2}[-/.][12][0-9]{3}' # год в конце
phone_p = r'\+[0-9()-]{5,30}[0-9]'

phones = re.findall(phone_p, text)
dates = re.findall(data_p1, text) + re.findall(data_p2, text)
files = []

for i in extensions:
    file_p = rf'[A-Za-z0-9_–()]+\{i}'
    found_files = re.findall(file_p, text)
    for j in found_files:
        files.append(j)



def appearance(name_list, name):
    print(f'///////{name}///////////')
    print(*name_list, sep='\n')
    print()

appearance(phones, 'phones')
appearance(dates, 'dates')
appearance(files, 'files')