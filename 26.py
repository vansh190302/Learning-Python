# def sum(a,b):
#     return a+b

# print(sum(1,2))

# sum = lambda a,b : a+b
# print(sum(5,7))
cube = lambda x : x**3
print(cube(5))

avg = lambda x,y,z : (x + y + z)/3
print(avg(1,5,10))
sum_undefined = lambda *args : (args)
print(sum_undefined(1,2,2,2,2,2))