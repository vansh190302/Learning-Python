class employee:
    _name = "vansh"
    def __init__(self):
        self.__name = "Vansh" #THIS IS AN EXAMPLE OF PRIVATE ACCESS MODIFIER
        print(f"The name inside the class is {self.__name}")
    def _funname(self):
        return "Hello World"
    def name(self):
        return "Hello World"

class programmer(employee):
    pass
e = programmer()
print(f"The name outside the class is {e._employee__name}")
print(e._funname())
#print(e._name()) #THIS WILL NOT WORK BECAUSE PRIVATE ACCESS MODIFIERS WON'T BE SHOWN   
# print(e.__dir__())
