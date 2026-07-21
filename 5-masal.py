import json
f = open('liyoha.json')
natija = json.load(f)
for i in natija['branches']:
    summa = 0
    for j in i['students']:
        summa+= j['payment']
    print(f"{i['name']} - tushumi = {summa}")
f.close()