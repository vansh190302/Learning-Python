# List Methods
l = [1.6,1.6,1,61,16,1684,31,861,5,148,16,85]
print(l)
l.sort(reverse = True) #Reversed the order of the list
l.append(7) #added 7 to the last of the list
print(l.count(1.6))
print(l.index(31))
m = l.copy()
m[0] = 0
print(m)
k = l+m
print(k)
l.extend(m)
print(l)
