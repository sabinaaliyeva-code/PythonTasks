import math
import sys  
sys.set_int_max_str_digits(100000)

n=int(input("Enter a integer to find its factorial: "))
if n>=0:
    result=math.factorial(n)
    print(f"The factorial of {n} is: {result}")
else:
    print("Factorial is not defined for negative integer.")





