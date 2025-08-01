#8. Write a Python program to enter P, T, R and calculate Simple Interest.

p = float(input("Enter value of p:"))
t = float(input("Enter value of t:"))
r = float(input("Enter value of r:"))

simple_interest = (p * t * r)/100

print(f"Simple interest is: {simple_interest}")
