a= int(input("Enter the number: "))

l=[]


def fibonacci(a,b=0,c=1):
    
    if a<=1:
        exit
    else:
        l.append(b)
        fibonacci(a-1,c,b+c)

fibonacci(a)
def factorial(a):
    if a==0 or a==1:
        return 1
    else:
        return factorial(a-1) * a

print(factorial(a))


print(l)