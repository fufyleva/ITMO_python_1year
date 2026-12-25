import re

with open('task2.html', 'r', encoding='utf-8') as file:
    text = file.read()

p = '<[^!/][^>]*>'
p1 = '<[a-z0-9]+>'
tags = set(re.findall(p1, text))
print(*tags, sep='\n')
