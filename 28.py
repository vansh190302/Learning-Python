import random
user = int(input("Choose 0 for Snake , 1 for Water , 2 For gun\n"))
comp = random.randint(0,2)

def check(comp , user):
    if(comp == user):
        return 0
    elif(comp == 0 and user == 1):
        return -1
    elif(comp == 0 and user == 2):
        return 1
    elif(comp == 1 and user == 0):
        return 1
    elif(comp == 1 and user == 2):
        return -1
    elif(comp == 2 and user == 1):
        return 1
    elif(comp == 2 and user == 0):
        return -1

print(f"You chose : {user}")
print(f"Computer chose : {comp}")

score = check(comp , user)
if (score == 0):
    print("It's a Draw")
elif (score == 1):
    print("You Won!!!")
else:
    print("You Lose")