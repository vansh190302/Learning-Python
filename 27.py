# MAP       FILTER       REDUCE
cube = lambda x: x**3

l = [1,3,4,7,8,9]
# newl = []
# for i in l:
#     newl.append(cube(i))
newl = list(map(cube , l))
print(newl)

def filter_func(a):
    return a%2 == 0

newf = list(filter(filter_func , l))
print(newf)

from functools import reduce

sum = lambda x,y: x+y
sumlist = reduce(sum , newl)
print(sumlist)
# a = 0
# for i in range(len(newl)):
#     a+=newl[i]
# print (a)