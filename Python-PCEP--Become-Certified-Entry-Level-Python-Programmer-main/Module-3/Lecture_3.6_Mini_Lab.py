'''
Mini Lab for Understadning precedence in operators - logical
'''

hot = True
sunny = False
weekend = True

print (hot and sunny)   # False
print (hot or sunny)    # True
print (not hot or (sunny and weekend))  # False
print ((hot and weekend) or not sunny)  # True