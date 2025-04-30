# TUPLE
tuple1=(1,2,1,3,4,5,6,1,23,5,3,7)
# tup[0] = 0 NOT POSSIBLE
res = tuple1.index(1,4,9) #finding index of 1 starting in range between 4 and 9
print(res)
print(type(tuple1) , tuple1)

temp = list(tuple1)
print(temp)
temp[0] = 0
temp.append(82)
temp.pop(5)
tuple2 = tuple(temp)
print(tuple2)