cities = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']
# cityies = [5, 7, 5, 8, 5]

cityies = [len(city) for city in cities]
max_cities = []
min_cities = []
for city in cities:
    if len(city) == max(cityies):
        max_cities.append(city)
    elif len(city) == min(cityies):
        min_cities.append(city)

print(f'Long Name City  : {', '.join(max_cities)}')
print(f'Short Name City : {', '.join(min_cities)}')


