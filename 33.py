class employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id
        print(f"The employee name with id {id} is {name}")
    def show(self):
        print("Hello world")

class programmer(employee):
    def __init__(self,name,id):
        self.name = name
        self.id = id
        print(f"name : {self.name} id : {self.id}")
    def showlang(self):
        print("The default language is Python")
e = programmer("Vansh",35)
e.showlang()
e.show()