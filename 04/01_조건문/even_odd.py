num1 = int(input('입력1: '))
num2 = int(input('입력2: '))

if num1 >= num2:
    big = num1
else:
    big = num2
print(f'큰 수: {big}')

if big % 2 == 0:
    print(f'짝홀수: even number')
else:
    print(f'짝홀수: odd number')


