## Write a function that returns if a number is odd or even

def odd_or_even(num):
    if num == 0:
        return 'Zero'
    
    elif num % 2 == 0:
        return 'Even'
    
    else:
        return 'Odd'
    
my_num = 7
result = odd_or_even(my_num)

print ('Number: ', my_num)
print ('Number is', result)