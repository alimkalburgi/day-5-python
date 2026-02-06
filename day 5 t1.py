# Function definition
def calc_rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter   


# Taking user input
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))

# Calling the function
area, perimeter = calc_rectangle(length, width)

# Printing the result
print("Area:", area, "Perimeter:", perimeter)
