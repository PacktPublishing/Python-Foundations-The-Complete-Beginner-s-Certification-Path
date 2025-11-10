marks = input('Enter the marks: ')
marks = int(marks)


if marks >= 95:
    grade = 'A+'

elif marks >= 90:
    grade = 'A'

elif marks >= 80:
    grade = 'B'

elif marks >= 70:
    grade = 'C'

elif marks >= 60:
    grade = 'D'

elif marks >= 55:
    grade = 'E'

else:
    grade = 'F'

print ('Your Marks: ', marks, '\nYour Grade: ', grade)