# Simple Calculator Using type casting

num1 = input('Enter first number: ')
num2 = input('Enter second number: ')

num1 = float(num1)
num2 = float(num2)

add = num1 + num2
subtract = num1 - num2
multiply = num1 * num2
divide = num1 / num2

add = str(add)
subtract = str(subtract)
multiply = str(multiply)
divide = str(divide)


print('Addition: ' + add + '\nSubtraction: ' + subtract + '\nMultiplication: ' + multiply + '\nDivision: ' + divide)