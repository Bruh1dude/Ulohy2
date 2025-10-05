cislo = int(input('Zadaj cislo '))

y=0
for i in range(1,cislo+1):
    if i % 2 ==0:
        y += i
        print(y)