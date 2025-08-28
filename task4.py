def sum_to_n(n):
    return n *(n + 1)//2

n = int(input("Enter a number to find the sum to it : "))

if n>=1:
    result = sum_to_n(n) 
    print(f"Sum from 1 to {n} is: {result}")
else:
    print("Please enter a positive number (1 or greater).")

    