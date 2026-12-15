import re

with open('task2.html', 'r', encoding='utf-8') as file:
    text = file.read()

p = '<[^!/][^>]*>'
tags = set(re.findall(p, text))
print(*tags, sep='\n')
print(len(tags))


