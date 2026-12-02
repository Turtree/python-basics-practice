import os

text = """id, name, pass
1, lee, soldesk1.
2, kim, soldesk2.
3, park, soldesk3.
"""

file1 = 'test.csv'
with open(file1, 'w') as fd:
    fd.write(text)

output = []
file1_path = os.path.abspath(file1)
with open(file1_path, 'r') as fd:
    for line in fd:
        cols = line.strip().split(',')
        if cols[0] == '2':
            cols[2] = ('pass1.')
        output.append(cols)

print(output)

file2 = 'test2.csv'
file2_path = os.path.abspath(file2)

with open(file2_path, 'w') as fd:
    for i in output:
        fd.write(','.join(i) + '\n')

print("[  OK  ] 변경된 CSV 파일이 저장되었습니다.")