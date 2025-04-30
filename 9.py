# def mean(a=8,b=6):
#     mean = (a+b)/2
#     print(mean)

# def isgreater(a,b):
#     if a>b:
#         print("The first number is greater than the second one")
#     elif b>a:
#         print("The second number is greater than the first one")
#     else:
#         print("Both the Numbers are Equal")
# def islesser(a,b):
#     pass
# a = 5
# b = 6
# mean(a,b)
# isgreater(a,b)
# print("Second Case:")
# c=4
# d=4
# mean(c,d)
# isgreater(c,d)
def mean(a,b):
    return (a+b)/2
def comparision(a,b):
    if(a<b):
        return(f"{b} is greater than {a}")
    elif a>b:
        return(f"{a} is greater than {b}")
    else:
        return("Both the numbers are equal.")
a=int(input("Enter the first number\n"))
b=int(input("Enter the second number\n"))
print(comparision(a,b))
print(mean(a,b))