#!/usr/bin/python3

citys = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']

def city_len_list():
    citys_len = []
    for city in citys:
        citys_len.append(len(city))

    return citys_len

def city_long_short_list(long_len, short_len):
    city_char_long = []
    city_char_short = []
    for city in citys:
        # print(city)
        if len(city) == long_len:
            city_char_long.append(city)
        elif len(city) == short_len:
            city_char_short.append(city)
    return city_char_long, city_char_short

def main():
    citys_len = city_len_list()

    city_char_long_len = max(citys_len)
    city_char_short_len = min(citys_len)

    city_char_long, city_char_short = city_long_short_list(city_char_long_len, city_char_short_len)

    print("Long Name City : ", ' '.join(city_char_long))
    print("Short Name City: ", ', '.join(city_char_short))

if __name__ == '__main__':
    main()
