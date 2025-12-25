limit = 150
powers = {}

for i in range(1,limit+1):
    powers[i] = i ** 5
for a in range(1,limit+1):
    for b in range(a,limit+1):
        for c in range(b,limit+1):
            for d in range(c,limit+1):
                sum_abcd = powers[a] + powers[b] + powers[c] + powers[d]
                for e in range(1,limit+1):
                    if sum_abcd*e == powers[e]:
                        print (a,b,c,d,e)
                        print(f'Сумма: {a+b+c+d+e} ')
                        exit()