class employee:
    def __init__(self , name , id):
        self.name = name
        self.id = id

class programmer(employee):
    def __init__(self, name , id , lang):
        super().__init__(name , id)
        self.lang = lang

vansh = programmer("Vansh" , 1 , "Python")
print(vansh.name)
print(vansh.id)
print(vansh.lang)
        