n = int(input("Listga qancha soz kiritmoqchi ekaningizni kiritng >>> "))
lst =[]
gram =[]
for  i in range(n):
    lst.append(input('sozni kiriting >>> '))
for i in lst:
    # print(i[-4:])
    if i[-4:].lower() == 'gram':
        gram.append(i)
print(gram)