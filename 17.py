marks = {
    "Physics" : 45,
    "Maths" : 25,
    "Chemistry" : 74,
    "Biology" : 48,
    "English" : 92
}
print(marks)
print(marks["Physics"])
print(marks.keys())
print(marks.values())

for a in marks.keys():
    print (f"The value corresponding to the {a} is  {marks[a]}")
    