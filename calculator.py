#python calculator
output = 0
operator = input("Enter the operator (+ - * /): ")
num1 = float(input("Enter the 1st number: "))
num2 = float(input("Enter the 2nd number: "))

if(operator == "+"):
    output = num1 + num2
    print(f"your answer is {output}: ")
elif(operator == "-"):
    output = num1 - num2
    print(f"your answer is {output}: ")
elif (operator == "*"):
    output = num1 * num2
    print(f"your answer is {output}: ")
elif(operator == "/"):
    output = num1 / num2
    print(f"your answer is {output}: ")
else:
    print("incorrect operator please try again")
