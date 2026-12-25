import re
import csv

id_p = r'(?<= )[0-9]+(?= )'
surname_p = '[A-Z][a-z]+'
email_p = r'[A-Za-z0-9.-]+@[A-Za-z0-9.-]+\.[A-Za-z0-9.-]+'
site_p = 'http[s]{0,1}://[^ ]+'
date_p = '[0-9]{4}-[0-9]{2}-[0-9]{2}'

with open('task3.txt') as in_file:
    text = in_file.read()

ids = re.findall(id_p, text)
surnames = re.findall(surname_p, text)
emails = re.findall(email_p, text)
dates = re.findall(date_p, text)
sites = re.findall(site_p, text)

data = []

for i in range(len(ids)):
    data.append([ids[i], surnames[i], emails[i], dates[i], sites[i]])

with open('task3_write.csv', 'w', newline='') as out_file:
    writer = csv.writer(out_file, delimiter=';')
    writer.writerows(data)
