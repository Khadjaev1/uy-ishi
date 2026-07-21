import json
f= open('liyoha.json')
natija = json.load(f)
lst = []
for i in natija['branches']:
     print(f"{i['name']} da o'qituvchilar soni = {len(i['teachers'])}")
f.close()