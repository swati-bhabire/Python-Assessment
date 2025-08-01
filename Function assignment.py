#1. Write a program to create a function that takes two arguments, name and age, and print their value.
def printValues(name, age):
    print(f'Name: {name}, Age: {age}')
    
printValues("Riya", "20")

#2. Write a program to create function calculation() such that it can accept two variables and calculate addition and subtraction.
#Also, it must return both addition and subtraction in a single return call

def calculation(a,b):
    addition = a + b
    subtraction = a - b
    return addition, subtraction

result_addition, result_subtraction = calculation(10, 5)
print('Addition: ', result_addition)
print('Subtraction: ', result_subtraction)

#3. Write a program to create a function show_employee() using the following conditions.
#   ● It should accept the employee’s name and salary and display both.
#   ● If the salary is missing in the function call then assign default value 9000 to salary

def show_employee(name, salary=9000):
    print(f'Emp Name: {name}')
    print(f'Emp Salary: {salary}')
    
show_employee("Nidhi", 40000)
show_employee("Navya")

#4. Accept a number from the user, create a function isPrime(), which accepts a number from a parameter & check prime or not.
# If number is prime return True & number else return false & number

def isPrime(num):
    if num <= 1:
        return False, num
    if num == 2:
        return True, num
    else:
        for x in range(2, num):
            if num % x == 0:
                return False, num
        return True, num
    
input = int(input("Enter a number: "))
is_prime, num_check = isPrime(input)
if is_prime:
    print(f'{is_prime}, {num_check}')
else:
    print(f'{is_prime}, {num_check}')
    
#5. Create menu driven calculation (add,sub,multiply, divide, mod) using function

def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b

def mod(a,b):
    return a%b

def calculation_menu():
    print("1. Addition")
    print("2. Subtract")