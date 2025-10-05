import math
odkial = int(input('Zadaj cislo odkial '))
pokial = int(input('Zadaj cislo pokial '))

for i in range(odkial,pokial + 1):
    print(i,round(math.sqrt(i),2))