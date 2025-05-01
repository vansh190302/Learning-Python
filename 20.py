word = input("Enter the word you want to decode :")
coding = True
if (len(word)>=3):
    r1 = "sfs"
    r2 = "asd"
    word = r1 + word[1:] + word[0] + r2
    print(word)
else:
    word = word[::-1]
    print(word)
# word = input("Enter the word you want to be decoded\n")
# if(len(word)>4):
#     r1 = "sas"
#     r2 = "asa"
#     word = r1 + word[:-1][::-1] + word[len(word)-1] + r2
#     print(word)