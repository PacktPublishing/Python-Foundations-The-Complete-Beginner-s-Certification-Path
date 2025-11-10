# Create a function to return the area of a circle
## A = pi(3.14) * radius **2


def calculate_circle_area(r):
    area = 3.14 * (r ** 2)

    return area


radius = 4
area_circle = calculate_circle_area(radius)

print ('Area of circle:', area_circle)