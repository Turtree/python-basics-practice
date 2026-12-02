jumin = input('주민등록번호: ')

ex1 = (int(jumin[0]) * 2
       + int(jumin[1]) * 3
       + int(jumin[2]) * 4
       + int(jumin[3]) * 5
       + int(jumin[4]) * 6
       + int(jumin[5]) * 7
       + int(jumin[7]) * 8
       + int(jumin[8]) * 9
       + int(jumin[9]) * 2
       + int(jumin[10]) * 3
       + int(jumin[11]) * 4
       + int(jumin[12]) * 5)

ex2 = ex1 % 11

if (11 - ex2) == int(jumin[-1]):
    print('유효하다.')
else:
    print('유효하지 않다.')