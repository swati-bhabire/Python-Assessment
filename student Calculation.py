#7. Write a Python program to enter marks of five subjects and calculate total, and percentage.

sub_eng = int(input("Enter English marks: "))
sub_mar = int(input("Enter Marathi marks: "))
sub_maths = int(input("Enter Maths marks: "))
sub_sci = int(input("Enter Science marks: "))
sub_his = int(input("Enter History marks: "))

total_marks = sub_eng + sub_mar + sub_maths + sub_sci + sub_his

percentage = (total_marks/500) * 100

print(f"Total marks is: {total_marks} and percentage is: {percentage}")