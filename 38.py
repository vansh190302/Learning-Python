class employee:
    company = "Apple"
    def show(self):
        print(f"The name is {self.name} and the company name is {self.company}")
    
    @classmethod
    def changecompany(cls , newcompany):
        cls.company = newcompany 

e = employee()
e.name = "Vansh"
e.show()
print("After changing the Company name")
e.changecompany("Google")
e.show()
