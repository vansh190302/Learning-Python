f = open('24.txt' , 'w')

f.write("Hello World")
f.close()

f = open('24.txt' , 'r')
text = f.read()
print(text)
f.close()