
import Fridge

LG = Fridge.Fridge()
apple = Fridge.Food()
banana = Fridge.Food()

LG.open()
LG.put(apple)
LG.put(banana)
LG.close()
print(f'냉장고 안에 있는 음식 : {LG.foods}')

