str_list = [
    "Артур",
    "Тигран",
    "Ростислав",
    "Евстигней",
    "Евлампий",
    "Ганджубас"
]
print("Список строк: ")
for string in str_list:
    print(f"- {string}")
count = 0
string_g = []
for string in str_list:
    if 'г' in string.lower():
        count += 1
string_g.append(string)        
print(f"\nКоличество строк, содержащих букву 'г': {count}")

    

