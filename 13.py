ques = ["ques1","ques2","ques3","ques4"]
ans = ["ans1","ans2","ans3","ans4"]
a=1000
b=2000
c=3000
d=4000

ans1 = input(ques[0])
if ans1.lower() == ans[0]:
    print("Correct answer. You have won", a, "INR\n")

    answer2 = input(ques[1])
    if answer2.lower() == ans[1]:
        print("Correct answer. You have won", b, "INR\n")

        answer3 = input(ques[2])
        if answer3.lower() == ans[2]:
            print("Correct answer. You have won", c, "INR\n")
            
            answer4 = input(ques[3])
            if answer4.lower() == ans[3]:
                print("Correct answer. You have won", d, "INR\n")
            else:
                print("Wrong answer.Your take home amount is",c,"INR\n")
        else:
            print("Wrong answer.Your take home amount is",b,"INR\n")
        
    else:
        print("Wrong answer.Your take home amount is",a,"INR\n")

else:
    print("Galat Jawab, Tumse na ho paai",0,"INR\n")
# ques = ["ques 1", "ques 2", "ques 3", "ques 4", "ques 5"]
# ans = ["ans 1", "ans 2", "ans 3", "ans 4", "ans 5"]
# a = 1000
# b = 0
# for i in range(len(ques)):
#     answer = input(ques[i]+"\n")
#     if answer.lower() == ans[i]:
#         print("Correct Answer")
#         b+=a
#     else:
#         print("Wrong Answer")
# print(f"You have received a total of {b} amount")