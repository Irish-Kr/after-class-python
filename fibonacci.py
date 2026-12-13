#FIBONACCI
import time
line = "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~"

def fib_term(k):
    if k <= 0:
        return 0
    elif k == 1:
        return 1
    else: 
        return fib_term(k-1) + fib_term(k - 2)

def fib_series(n):
    if n <= 0:
        return []
    return [fib_term(i) for i in range(n)]

num = int(input("Enter the number of terms in the Fibonacci series: "))
result = fib_series(num)
print("Fibonacci series: ", result)

#EXTRA 
#FACTORIAL IN A FOR LOOP

print(line)
time.sleep(1)

def factorial(n):
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    return factorial

num = int(input("Enter a number to calculate its factorial: "))
if num < 0:
    print("Factorial is not defined for negative numbers.")
elif num == 0:
    print("The factorial of 0 is 1.")
else:
    result = factorial(num)
    print(f"The factorial of {num} is: {result}")