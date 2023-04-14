def factorial(num):
    if (num==1 or num ==0):
        return 1
    else:
        return num*factorial(num-1)
a = factorial(8)
print(a)

def fibonacci(num):
    if (num ==0 or num ==1):
        return num
    else:
        return  fibonacci(num-1) + fibonacci(num-2)
num1 = int(input("Enter the Number "))
a= fibonacci(num1)
print(a)
