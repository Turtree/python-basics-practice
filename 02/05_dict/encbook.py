print('===== encbook 가지고 decbook 만들고 싶다. =====')

encbook = {'A': 'F', 'B': 'G', 'C': 'H', 'D': 'I', 'E': 'J', 'F': 'K', 'G': 'L',
           'H': 'M', 'I': 'N', 'J': 'O', 'K': 'P', 'L': 'Q', 'M': 'R', 'N': 'S',
           'O': 'T', 'P': 'U', 'Q': 'V', 'R': 'W', 'S': 'X', 'T': 'Y', 'U': 'Z',
           'V': 'A', 'W': 'B', 'X': 'C', 'Y': 'D', 'Z': 'E'}

print('=== version 1 ===')
decbook = {}
for i in encbook:
    decbook[encbook[i]] = i

print(decbook)


print('=== version 2 ===')

# decbook = dict([(value, key) for (key, value) in encbook.items()])
decbook = {value: key for (key, value) in encbook.items()}

print(decbook)