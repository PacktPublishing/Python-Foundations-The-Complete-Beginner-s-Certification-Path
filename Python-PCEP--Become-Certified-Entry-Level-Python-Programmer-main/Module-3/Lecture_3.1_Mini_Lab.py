'''
A progoram to apply 6 arithmetic operations in python
Adiition, Subtraction, Multiplication
Division, Modulus, Exponential
'''

num1 = input('Enter first number: ')
num2 = input('Enter second number: ')

num1 = float(num1)
num2 = float(num2)

# Apply operations
add = num1 + num2
sub = num1 - num2
mult = num1 * num2
div = num1 / num2
mod = num1 % num2
exp = num1 ** num2

print ('Input numbers are: ', num1, num2)
print ('Addition operation result: ', add)
print ('Subtraction operation result: ', sub)
print ('Multiplication operation result: ', mult)
print ('Division operation result: ', div)
print ('Modulus operation result: ', mod)
print ('Exponential operation result: ', exp)