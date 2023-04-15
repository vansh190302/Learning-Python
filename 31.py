def greet(fx):
    def mfx(*args , **kwargs):
        print("Good Morning")
        fx(*args , **kwargs)
        print("Thanks for using this function")
    return mfx
@greet
def hello():
    print("Hello User")

@greet
def add(*num):
    sum = 0
    for i in num:
        sum = sum+i
    print(sum)
hello()
a = add(1,4,6,8,9,10)