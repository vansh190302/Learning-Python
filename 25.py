f = open('25.txt' , 'w')
f.write("Hello World \nHow are You \nMy name is Vansh")
f.close()

f = open('25.txt' , 'rt')

while True:
    line = f.readline()
    if not line:
        break
    print(line)

f.close()

f = open('25.txt' , 'rt')

f.seek(6)

text = f.read(4)
print(f.tell())
print(text)
f.close()