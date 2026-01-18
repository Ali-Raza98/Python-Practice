for i in range(1,11):
    for j in range(1,11):
        print(i ,"*",j ,"=", i*j , end="\t")
    print()


user_input = ""
while user_input != "quit":
    user_input = input("Enter something (or 'quit' to exit): ")
    print("You entered:", user_input)


for i in range(10,-1,-1):
    if i ==5:
        print("Halfway point reached!")
    print(i)

