def kontakt(dct:dict, search:str):
    if search.lower() in dct:
        print(dct[search])
    else:
        print(f"{search} xaqida malumot topilmadi")
dct = {}
search = ''
while True:
    ism = input("ism kiriting >>> ")
    if ism.lower() == 'search':
        break
    dct[ism] = input(f"{ism}ni raqamini kiriting >>> ")
search = input("qidirmoqchi bolgan kontaktni ismini kiritng >>> ")
natija = kontakt(dct,search)