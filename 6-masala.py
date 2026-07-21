import json
f = open('liyoha.json')
natija = json.load(f)
for i in natija['branches']:
    for j in i['teachers']:
        if j['experience'] >= 5:
            print(f"tajribasi 5 yildan oshgan o'qituvchi ismi: {j['name']} tajribasi: {j['experience']}")
f.close()