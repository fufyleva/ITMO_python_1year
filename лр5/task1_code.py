import re

with open('task1-en.txt', encoding='utf-8') as file:
    text = file.read()

p_words_3_5 = r'\b[a-zA-Z]{3,5}\b' #/b – сосед не буква
p_numbers_4plus = r'\b[0-9]{4,}\b'

words = re.findall(p_words_3_5, text)
numbers = re.findall(p_numbers_4plus, text)

print('Words len 3-5: ', *words)
print('Numbers >99: ', *numbers)