import json
f = open('liyoha.json')
natija = json.load(f)
# for i in natija['branches']:
mex = max(natija['branches'], key = lambda x: max(i['payment'] for i in x['students']))
# print(mex['name'], end=" ")
# for i in mex['students']:
maxx = max(mex['students'], key = lambda x: x['payment'])
print(f"eng kop tolayotgan o'quvchi {mex['name']}da ismi {maxx['name']} to'layotgan summasi - {maxx['payment']}")
f.close()