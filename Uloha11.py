cislo = int(input('Zadaj cislo '))

for i in range(0,cislo+1):
    if i % 7 == 0 and i % 4 == 0:
        print(i)