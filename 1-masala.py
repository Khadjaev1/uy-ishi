import json
f = open('liyoha.json')
natija = json.load(f)
for i in natija['branches']:
    print(i['name'])
f.close()