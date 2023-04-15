class person:
    # name = "Vansh"
    # occupation = "Software Developer"
    def __init__(self ,name , occupation):
        self.name = name
        self.occupation = occupation
        print(f"{self.name} is a {self.occupation}")

a = person("Vansh" , "Software Developer")
b = person("Vansh Kushwaha" , "Web Developer")