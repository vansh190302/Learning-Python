# a = int(input("Enter the number : "))

# match a:
#     case 0:
#         print("The number is zero")
#     case 24:
#         print("The number is 24")
#     case _ if a != 90:
#         print("The number is ", a, "And not 90")
#     case _:
#         print("The number is " , a)
a = int(input("enter your age"))
match a:
    case 0:
        print("yoru age is 0")
    case 24:
        print("yoru age is 24")
    case _ if a<=90:
        print("you are not a seniior citizen")
    case _:
        print("your age is", a)