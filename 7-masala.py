import json
f= open('liyoha.json')
natija = json.load(f)
for i in natija['branches']:
    for j in i['students']:
        if j['course'].lower() == 'python':
            print(i['name'])
f.close()