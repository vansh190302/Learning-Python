a = "Hey, My name is {1} and I am from {0}"
country = "India"
name  = "Vansh"
print(a.format(country,name))
print(f"Hey, My name is {name} and I am from {country}")
# DOC STRING
def square(n):
    '''In this function we find out the Square of a given number'''
    print(n**2)
square(5)
print(square.__doc__)