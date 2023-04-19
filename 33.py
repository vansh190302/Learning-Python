class employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id
        print(f"The employee name with id {id} is {name}")

class programmer(employee):
    def showlang(self):
        print("The default language is Python")
e = programmer("Vansh",35)
e.showlang()