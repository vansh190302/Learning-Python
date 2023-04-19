class employee:
    company = "Google"
    no_of_employee = 0
    def __init__(self,name):
        self.name = name
        self.raise_amount = 0.02
        employee.no_of_employee += 1
    def show(self):
        print(f"The Employee {self.name} with employee number {employee.no_of_employee} has a a raise of {self.raise_amount} in the company {self.company}.")
 
e = employee("Vansh")
e.raise_amount = 0.34
e.company = "Google India"
e.show()
# Employee 2
e1 = employee("vk")
e1.show()

