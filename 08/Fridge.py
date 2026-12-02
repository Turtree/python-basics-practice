class Fridge:
    isOpened = False
    foods = []

    def open(self):
        self.isOpened = True
        print('[  OK  ] 냉장고 문이 열렸습니다.')

    def put(self, food):
        if self.isOpened:
            self.foods.append(food)
            print(f'[  OK  ] 냉장고에 {food}을(를) 넣었습니다.')
        else:
            print('[ FAIL ] 냉장고 문이 닫혀있어 음식을 넣을 수 없습니다.')

    def close(self):
        self.isOpened = False
        print('[  OK  ] 냉장고 문이 닫혔습니다.')

class Food:
    pass