a = input("Enter the Number : ")
print(f"The Multiplication table of {a} is :")

try:
    for i in range (1,11):
        print(f"{int(a)} * {i} = {int(a)*i}")
except Exception as e:
    print(e)
finally:
    print("Always Exected Statement")

