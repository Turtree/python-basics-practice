milk_orders = {'101': {'milk':1, 'yogurt': 5},
               '102': {'milk':2},
               '103': {'milk': 1, 'yogurt': 10},
               '104': {'yogurt': 15}}

for k in milk_orders:
    if milk_orders[k].get('milk') != None:
        print(f'{k} 호 milk : {milk_orders[k].get('milk')}')