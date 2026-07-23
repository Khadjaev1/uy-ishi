def students(lst:list[int], grade:int):
    cnt = 0
    for i in lst:
        if i >= grade:
            cnt+=1
    print(cnt)
n  = int(input("N ga qiymat bering >>> "))
grade = int(input("imtixondan o'tish baxosini kiriting >>> "))
lst = []
for i in range(n):
    lst.append(int(input(f"{i+1} chi oquvchining baxosini kiriting >>> ")))
natija = students(lst,grade)
