# GENERATORS
def generator():
    for i in range(10000000000):
        yield i

gen = generator()
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))

# for j in gen:
#     print(j)
