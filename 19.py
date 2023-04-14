a = int(input("Enter Number between 4 and 8\n"))

if(a<4 or a>8):
    raise ValueError("The value should be between 4 and 8")