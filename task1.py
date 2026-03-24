#function to calculate factorial using loop
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact
#calling the function
number = int(input("Enter a number:"))
result = factorial(number)
print(f"The factorial of {number} is  :{result}")