import sys
sys.set_int_max_str_digits(1000000)


a=int(input("Enter first number: "))
b=int(input("Enter second number: "))

operations=input("Enter operation (+, -, *, /, %,**,//): ").split()

for operation in operations:
    
    if operation=='+':
        result=a+b
    elif operation=='-':
        result=a-b
    elif operation=='*':
        result=a*b
    elif operation=='**':
        result=a**b
    elif operation=='//':
        if b!=0:
            result=a//b
        else:
            result="Error: Division by zero"
    elif operation=='/':
        if b!=0:
            result=(a/b)
        else:
            result="Error: Division by zero"
    elif operation=='%':
        if b!=0:
            result=a%b  
        else:
            result="Error: Division by zero"
    else:
        result="Invalid operation"
    
    print(f"The result of {a} {operation} {b} is: {result}")




 