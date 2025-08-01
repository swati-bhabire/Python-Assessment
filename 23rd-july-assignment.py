#1. Python program to remove given character from String.

new_string = "Hello World!"
new_string = new_string.replace("o", "")
print(f"Result is: {new_string}")

#2. Python Program to count occurrence of a given characters in string.

s = "Tanvish Khade"
count = s.count('a')
print("Count of a: ", count)

#3. Python program to check if a String is palindrome or not.

s1 = "swati"
if s1 == s1[::-1]:
    print("Pallindrome")
else:
    print("Not Pallindrome")
    
#4. Python program to check if a given character is vowel or consonant.

s2 = "s"
count = 0
for ch in s2:
    if ch in 'aeiou':
        print("Vowel")
    else:
        print("Consonant")
    
#5. Python program to check if a given character is digit or not.

name1 = "swati123"
if(ord(ch) >= 48 and ord(ch) <= 57):
    print("given character is digit")
else:
    print("not digit")

#6. Python program to check if a given character is digit or not using isdigit() method.

str1 = "swati123"
if str1.isdigit():
    print("given character is digit")
else:
    print("not digit")
    
# 7.Python program to replace the string space with a given character.

s = "Hello World"
s = s.replace(' ', '-')
print(s)

#8. Python program to replace the string space with a given character using replace() method.
s1 = "Hello World"
s1 = s1.replace(' ', '-')
print(s1)

#9. Python program to convert lowercase char to uppercase of string.
x = "Python Program"
y = x.upper()
print(y)

#10. Python program to convert lowercase vowel to uppercase in string.


#11. Python program to delete vowels in a given string.
string = "Hello students"

vowels = 'aeiou'
result = ""

for char in string:
    if char not in vowels:
        result = result + char

print("After removing Vowels: ", result)

#12. Python program to count Occurrence Of Vowels & Consonants in a String.
