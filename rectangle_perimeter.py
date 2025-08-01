#9. Write a Python program to enter length and breadth of a rectangle and find its perimeter.

length = int(input("Enter length: "))
width = int(input("Enter width: "))

rect_perimeter = 2*(length + width)

print(f"Perimeter of the rectangle is: {rect_perimeter}")