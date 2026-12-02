prompt = """
1. add
2. del
3. list
4. quit

"""

def add():
    print('[ INFO ] ADD')

def delete():
    print('[ INFO ] DEL')

def list():
    print('[ INFO ] LIST')

number =0
# while number != 4:
while True:
    print(prompt)
    number = int(input("Enter number : "))
    if number == 1:
        add()
    elif number == 2:
        delete()
    elif number == 3:
        list()
    elif number == 4:
        break
    else:
        print('[ INFO ] 없는 CMD 입니다.')
