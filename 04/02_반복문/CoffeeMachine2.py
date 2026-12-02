coffee = 5
price = 300

while True:
    money = int(input('돈을 넣어주세요 : '))
    if money < price:
        print('[ FAIL ] 돈이 부족합니다. 커피는 한잔에 300원입니다.')
        continue
    else: pass
    while True:
        count = int(input('원하는 커피 개수를 입력하세요 : '))
        if count <= 0:
            print('[ FAIL ] 적어도 한 개의 커피 개수를 입력하세요.')
            continue
        elif coffee < count:
            print(f'[ FAIL ] 자판기 내 커피가 부족합니다. 남은 커피 {coffee}개')
            continue
        else: break
    if money < count * price:
        print('[ FAIL ] 돈이 부족합니다. 커피는 한잔에 300원입니다.')
        continue
    else:
        money -= count * price
        coffee -= count
        print(f'[  OK  ] 커피 {count}개를 제공합니다.')
        print(f'[  OK  ] 거스름돈은 {money}원입니다.')
        print(f'[  OK  ] 남은 커피는 {coffee}개입니다.')
        if coffee == 0:
            print(f'[ INFO ] 자판기 내 커피가 존재하지 않습니다. 자판기를 종료합니다.')
            break

