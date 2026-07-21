import json
f= open('liyoha.json')
natija = json.load(f)
for i in natija['branches']:
    for j in i['teachers']:
        if j['subject'].lower() == 'python':
            print(f"filial: {i['name']} , ismi: {j['name']} , tajribasi: {j["experience"]}")
f.close()