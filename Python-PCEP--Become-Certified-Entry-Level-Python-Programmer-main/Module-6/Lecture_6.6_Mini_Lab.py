# Recursive function to compute the factorial of a number

def factorial(n):
    if n == 0:       # Base Case
        return 1
    
    else:           # Recursive Case
        multiply = n * factorial(n - 1)
        return multiply

num = 3
result = factorial(num)

print ('Number: ', num)
print ('Factorial: ', result)