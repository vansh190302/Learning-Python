# Set will not repeat data and is unordered
s = {2,5,6,7,2,2,2,2,2}
print(s)

vansh = set()
print(type(vansh))

for a in s:
    print(a)

s1 = {1,2,5,6,7}
s2 = {3,6,1,5,7}
print(s1.union(s2))
s3 = s1.symmetric_difference(s2)
print(s3)
print(s1.isdisjoint(s2))