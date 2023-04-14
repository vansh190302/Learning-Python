# List Methods
l = [1.6,1.6,1,61,16,1684,31,861,5,148,16,85]
print(l)
l.sort(reverse = True)
l.append(7)
print(l.count(1.6))
print(l.index(31))
m = l.copy()
m[0] = 0
print(m)
k = l+m
print(k)
l.extend(m)
