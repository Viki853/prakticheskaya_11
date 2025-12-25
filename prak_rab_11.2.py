bull = 10
cow = 5
baby_cow = 0.5

start_money = 100

for bull in range (0,10+1):
    for cow in range (0,20+1):
        for baby_cow in range (0,200+1):
            total_cost =  bull*10+cow*5+baby_cow*0.5
            if total_cost == start_money:
                print(f'Быки в кол-ве {bull} штук')
                print(f'Коровы в кол-ве {cow} штук')
                print(f'Телята в кол-ве {baby_cow} шутк')
                print('')