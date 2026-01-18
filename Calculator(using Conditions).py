opr=input("Enter the opr(+,-,*,/):")
num1=int(input("Enter a value1:"))
num2=int(input("Enter a value2:"))

if opr=="+":
    print(num1+num2,"it is sum")
elif opr=="-":
    print(num1-num2,"it is subtraction")   
elif opr=="*":
    print(num1*num2,"it is multi")    
elif opr=="/":
    print(num1/num2,"it is division")      
else:
    print("invalid oprs")    



    # if we have to not use else statement then we use if statement at end by this
opr=input("Enter the opr(+,-,*,/):")
num1=int(input("Enter a value 1:"))
num2=int(input("Enter a value 2:"))

if opr=="+":
    print(num1+num2,"it is sum")
if opr=="-":
    print(num1-num2,"it is subtraction")   
if opr=="*":
    print(num1*num2,"it is multi")    
if opr=="/":
    print(num1/num2,"it is division")      
if opr!="+" and opr!="-" and opr!="*" and opr!="/":
    print("invalid oprs")    


