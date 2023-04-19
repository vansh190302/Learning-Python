x = [1,2,3,4,2]
print(dir(x))
# print(x.count(2))r
x.pop()
for i in x:
    print(i)

class person:
    def __init__(self , name , age):
        self.name = name 
        self.age = age
        self.id = 1 

p = person("Vansh" , 21)
print(p.__dict__)

print(help(person))