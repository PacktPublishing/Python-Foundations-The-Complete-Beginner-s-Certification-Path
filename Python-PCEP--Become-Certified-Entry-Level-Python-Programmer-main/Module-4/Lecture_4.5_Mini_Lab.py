# Creating a age checker
## Senior (65+), Adult (18-64), Teenager(13-18), Child(<12)##

age = 14

if age <= 18:
    print ('You are under 18')

    if age >= 13 and age <= 18:
        age_text = 'Teenager'
    
    else:
        age_text = 'Child'

else:
    print ('You are over 18')

    if age <= 65:
        age_text = 'Adult'
    
    else:
        age_text = 'Senior'

print ('Your age:', age, '\nand you are an ', age_text)