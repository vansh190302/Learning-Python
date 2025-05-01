# a = input("Enter the Number : ")
# print(f"The Multiplication table of {a} is :")

# try:
#     for i in range (1,11):
#         print(f"{int(a)} * {i} = {int(a)*i}")
# except Exception as e:
#     print(e)
# finally:
#     print("Always Expected Statement")
try:
    num = int(input("Enter a number: "))
    print(f"10 divided by {num} is {10 / num}")
except ZeroDivisionError:
    print("You can't divide by zero!")
except ValueError:
    print("Please enter a valid number!")
finally:
    print("This block always runs.")

