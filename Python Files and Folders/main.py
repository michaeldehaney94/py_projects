from pathlib import Path

p1 = Path('files/ghi.txt')
print(type(p1))

# create and add text to a text file
if not p1.exists():
    with open(p1, 'w') as file:
        print(file.write('Sam Sharpe last words were, "I would rather die upon yonder gallows than live in slavery."'))


# print file name
print(p1.name)
# print filename without extension
print(p1.stem)
# print file extension
print(p1.suffix)

# extract and print filepath for directory
p2 = Path('files')
print(p2.iterdir())
for item in p2.iterdir():
    print(item)

# extract filepath for all files using list
print(list(p2.iterdir()))


