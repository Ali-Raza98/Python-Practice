name=input("Enter ur name:-")
print("\nWelcome to see u",name,"On kon banega crorepati!\n")
print("Here is ur first question:-\n")

Question=["What is captial of Pakistan?","How many provinces of Paksitan?","City of lighting is?","Heart of Pakistan is which city?"]
Answers=["Islamabad","5","Karachi","Lahore"]
Answers[0]="islamabad"
a=1000
b=2000
c=3000
d=4000
Answers1=input(Question[0])
if Answers1==Answers[0]:
    print("Correct answer yuo have won",a,"PKR\n")
else:
        print("You have to back home with",0,"PKR\n")      

        Answers2=input(Question[1])
        if Answers2==Answers[1]:
         print("Corect answer you have won",b,"PKR\n")     
        else:
         print("You have to back home with",a,"PKR\n") 
        Answers3=input(Question[2])
        if Answers3==Answers[2]:
            print("Correct answer you have won",c,"PKR\n")
        else:
            print("You have to back home with",b,"PKR\n")

            Answers4=input(Question[3])
            if Answers4==Answers[3]:
                print("Correct answer you have won",d,"PKR\n")
            else:
                print("You havr to back home with",c,"PKR\n")
        
                   
           

