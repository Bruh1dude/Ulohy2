
zaciatok = int(input('Zadaj zaciatok '))
koniec = int(input('Zadaj koniec '))

y=0
for i in range(zaciatok,koniec+1):
    if i % 8 ==0:
        y += 1
        print(y)