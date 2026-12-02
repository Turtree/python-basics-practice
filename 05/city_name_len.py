#!/bin/bin/python3

def cities_len(list1):
    # * input: list(list1)
    # * output: list(list2)
    # * functions:
    #   - list1을 받아서 글자 수를 가지는 list2를 생성하기
    list2 = []
    for word in list1:
        # print(word,len(word))
        list2.append(len(word))
    # print(list2)
    return list2

def cities_max_min(list1):
    # * input: list(list1) => [5, 7, 5, 8, 5]
    # * output: max, min   => 8, 5
    # * functions:
    #   - list1을 입력 받아서 가장 큰 글자 수, 가장 작은 글자 수를 입력
    return max(list1), min(list1)

def main():
    cities = ['seoul', 'deajeon', 'kimpo', 'suncheon', 'pusan']

    # 새로운 리스트 만들기
    cities_len_list = cities_len(cities)

    # 큰 값, 작은 값
    max_len, min_len = cities_max_min(cities_len_list)
    print(max_len, min_len)

    # 2개의 list에 나누어 담기
    max_len_cities, min_len_cities = deploy_list(cities, max_len, min_len)

    # 출력폼 맞추기
    outputform(max_len_cities, min_len_cities)

def outputform(list1, list2):
    # * input: list(list1), list(list2)
    # * output: 출력폼 맞추기
    print(f'Long Name City  : {', '.join(list1)}')
    print(f'Short Name City : {', '.join(list2)}')
    return

def deploy_list(list1, mx, mi):
    # * input: list(list1), int(mx), int(mi)
    # * output: list(max_list), list(min_list)
    # * functions:
    max_len_list = []
    min_len_list = []
    for word in list1:
        if len(word) == mx:
            max_len_list.append(word)
        elif len(word) == mi:
            min_len_list.append(word)
    return max_len_list, min_len_list




if __name__ == '__main__':
    main()