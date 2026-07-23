a = [
[1, 2],
[3, 4]
]
b = [
[5, 6],
[7, 8]
]

c1 = []
for i , v in enumerate(a):
    c = []
    c1.append(c)
    for j , val in enumerate(v):
        c.append(val + b[i][j])
        
print(c1)