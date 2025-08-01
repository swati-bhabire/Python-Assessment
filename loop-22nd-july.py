#---------WAP to print
#1
#1 2
#1 2 3
#1 2 3 4
#1 2 3 4 5

'''row = 1
while row <= 5:
    col = 1
    while col <= row:
        print(col, end=" ")
        col += 1
    print("")
    row +'= 1'''
    
# dry run

'''#row = 1      row<=5      col=1       col<=row        print(col)        col+=1       row+=1
#    1         1<=5          1           1<=1              1                2
#    2         2<=5          2           2<=1----->false--------------------------->     2
    
#    2         2<=5          1           1<=2              1  2              2
                            2           2<=2            print 2on above     3
                            3           3<=2----->false--------------------------->     3
                            
#    3         3<=5          1           1<=3              1  2  3           2
                            2           2<=3            print 2on above     3
                            3           3<=3            print 3on above     4
                            4           4<=3----->false--------------------------->     4
                            
#    4         4<=5          1           1<=4             1  2  3  4         2
                            2           2<=4            print 2on above     3
                            3           3<=4            print 3on above     4
                            4           4<=4            print 4on above     5
                            5           5<=4----->false--------------------------->     5
                            
#    5         5<=5           1           1<=5             1  2  3  4  5     2
                             2           2<=5            print 2on above     3
                             3           3<=5            print 3on above     4
                             4           4<=5            print 4on above     5
                             5           5<=5            print 5on above     6
                             6           6<=5----->false--------------------------->     6
                             
#    6         6<=5 ---------------------->false'''
    
#-----------WAP to print a pattern
#   * * * * * 
#   * * * *
#   * * * 
#   * * 
#   * 

'''row = 1
while row <= 5:
    col = 5
    while col >= row:
        print("*", end=" ")
        col -= 1
    print("")
    row += 1'''

# dry" run

"""row=1       row<=5          col=5          col>=row             print *         col-1       row+1
  1          1<=5             5               5>=1               * * * * *          4
                              4               4>=1                                  3
                              3               3>=1                                  2
                              2               2>=1                                  1
                              1               1>=1                                  0
                              0               0>=1          false                              2
                              
                                  
  2         2<=5              5               5>=2               * * * *            4
                              4               4>=2                                  3
                              3               3>=2                                  2
                              2               2>=2                                  1
                              1               1>=2          false                               3
                              
  3         3<=5              5               5>=3               * * *              4
                              4               4>=3                                  3
                              3               3>=3                                  2
                              2               2>=3          false                               4
                             
  4         4<=5              5               5>=4               * *                4
                              4               4>=4                                  3
                              3               3>=4          false                               5
                              
  5         5<=5              5               5>=5               *                 4
                              4               4>=5          false                               6
                            
  6         6<=5--------------------->false"""
                              
                              
    
#--------------WAP to print
#   5 4 3 2 1
#   5 4 3 2
#   5 4 3
#   5 4 
#   5

'''row = 1
while row <= 5:
    col = 5
    while col >= row:
        print(col, end=" ")
        col -= 1
    print("")
    row += 1'''
    
# WAP to print the following fibonacci series (latest adjacent number sum)
# 0  1  1  2  3  5  8

a = 0
b = 1
next = b
count = 0
print(f'{a} {b}', end=" ")
while count <= 10:
    print(next, end=" ")
    count += 1
    a,b = b, next
    next = a + b
print("")


# Accept the number & find it is prime number or not
'''num = int(input("Enter a number: "))

if num == 0 or num == 1:
    print(num, "is a not prime number")
elif num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is a not prime number")
            break
    else:
        print(num, "is a prime number")
else:
   print(num, "is a not prime number")'''
   
# WAP to print the sum of each digit
'''num = int(input("Enter a number: "))
sum = 0

while num > 0:
    sum += num % 10
    num //= 10
print(f"Sum of a number {sum}")'''
    



