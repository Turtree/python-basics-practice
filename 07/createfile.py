import os

content = """반갑습니다. 
python 개발자 여러분 한살 더 드셨죠!
올 한해는... 행복한 가득한 한해가 되었으면 합니다."""

if os.path.isdir('/home/soldesk/test') == False:
    os.mkdir('/home/soldesk/test')

file = '/home/soldesk/test/test.txt'
with open(file, 'w') as fd:
    fd.write(content)

fd.close()

print(open(file).read())

os.remove(file)