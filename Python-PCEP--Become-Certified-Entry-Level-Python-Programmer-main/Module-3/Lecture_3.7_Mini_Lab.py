'''
A convertor to convert temperature from Celsius to Fahrenheit
'''

temp = input('Enter the temperature in Celsius: ')

temp = float(temp)

temp_f = (temp * 9/5) + 32
temp_f = str(temp_f)

print ('Temperature converted to Fahrenheit:\t' + temp_f + ' fahrenheit')