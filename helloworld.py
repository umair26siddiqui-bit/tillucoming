# a = 4 
# # # # this is my variable (comments) 
# b = 3 
# c = a + b 
# print(c) 

# python  comments (cntrl + /) 
# 1 . Inline Comment ==> #this is my class. 

# 2 . Multiline Comment  ==> 
# # this is python .
# # this is variable.
# # this is datatype . 

# 3. DocString Comment  ==> 

# '''
# this is my class 
# '''

# a = ''' this is my class'''

# Conditional Statements ==> 
# 1. if 
# 2. elif 
# 3. else  



# Example.1 

# a = input("Enter your name:")
# a = "rahul" 
# a = "Good"
# a = "mona"
# if (a == "Good"):
#     print("yes") 
# elif(a == "bad"):
#     print("no") 
# elif(a == "mona"):
#     print("oppps") 
# elif(a == "Chirag"):
#     print("nope") 
# else :
#     print("Oops ..try again") 


# # # # # Example.2 
# age = int(input("Enter your age:"))  
# if(0<=age<=20):
#     print("child") 
# elif(21<=age<=50):
#     print("young")
# elif(51<age<=100):
#     print("old")
# else :
#     print("Adult") 

# # Example.3 
# item = input("Enter your yummy item:")
# if (item == "burgur"):
#     print("Your order is burgur and its price is 50 rupees...")
# elif(item == "Pizza"):
#     print("Your order is Pizza and its price is 200 rupees...") 
# elif(item == "coffee"):
#     print("Your order is coffee and its price is 200 rupees...") 
# elif(item == "Sandwich"):
#     print("Your order is Sandwich and its price is 100 rupees...")  
# elif(item == "Vada Paav"):
#     print("Your order is vada paav and its price is 300 rupees...")  
# elif(item == "Paav"):
#     print("Your order is paav and its price is 90 rupees...")  
# elif(item == "cake"):
#     print("Your order is cake and its price is 390 rupees...")  
# elif(item == "poha"):
#     print("Your order is poha and its price is 100 rupees...")  
# else :
#     print("Oops not any item here .....") 


# Loop ==> 1. for 2. while 
# write a program who print from 1 to 100 . 
# a = 1 
# print(a) 
# b = 2 
# print(b) 
# c = 3 
# print(c)9


# index = 0 length = 1   Backward length = -1
# 1 . for loop 

# method -1 

# for i in range(10):
#     print(i)

 
# # method -2 
# # for i in range(min_number , max_number , step_number) 


# for r in range(15 ,150 ,15):
#     print(r) 

# # method -3 

# a = "Hello"
# for r in a : 
#    print(r , end=" ") 


# 2. while loop  ==> 1. initialization 2. condition 3. increment/decrement 

# Q.1 Write a program who print from  -90 to 90
# i = -90 #starting value  
# n = 99 #last value 
# while(i<=n):  #condition 
#     print(i) 
#     i = i + 5

# # Q.2 Write a program who print from -900 to -92 and our step value is 5 . 
# i = -900
# n = -92
# while(i<=n):
#     print(i) 
#     i = i + 5

# # Q.3 Write a user defined program who print from user's  condition . 
# i = int(input("Enter Start number:"))
# n = int(input("Enter last number:")) 
# p = int(input("Enter your step value:"))
# while(i>=n):
#     print(i) 
#     i = i - p


# Task 
# Q.1 write a program who print from 10 to 1 by the help of while loop . 
# i = 10
# n = 1
# while(i>n):
#     print(i)
#     i = i - 1


# Q.2 write a program who print from 10 to 30 with difference of 5 by the help of for loop ? 
# a= int(input("enter start value: "))
# b= int(input("enter end value: "))
# c= int(input("enter step value: "))
# for i in range(a,b,c):
#    print(i)  
          
# Q.1  Write a program to find sum of square/cube from 1 to n ?  
# i = 1 #starting number
# n = int(input("Enter your last number:"))  #last number 
# sum = 0 
# while(i<=n):
#     sum = sum + (i*i)   #condition 
#     i = i + 1     #increment 
# print("Addition = " , sum) 

# step => 1*2 + 22 + 32 + 4*2 = 1 + 4 + 9 + 16  = 30 

# step-1 
# i = 1 , n = 4  , while(1<=4):
#                      sum = 0 + (1*1)  = 1 
#                      i = i+1 =>  1+1 = 2 
# i = 2 , n = 4  ,sum = 1 ,  while(2<=4):
#                      sum = 1 + (2*2)  = 5
#                      i = i+1 =>  2+1 = 3 
# i = 3 , n = 4  , sum = 5 ,  while(3<=4):
#                      sum = 5 + (3*3)  = 14
#                      i = i+1 =>  3+1 = 4 
# i = 4 , n = 4  ,sum =14 ,   while(4<=4):
#                      sum = 14 + (4*4)  = 30  
#                      i = i+1 =>  4+1 = 5 
# i = 5 , n = 4  ,sum =30 ,   while(5<=4):



# Q.2 Write a program to print only even numbers between 2 to n ? 
# i = 2
# n = int(input("Enter last number:")) 
# while(i<=n):
#     print(i) 
#     i = i + 2 


# Step-1 
# i = 2 , n = 9 while(2<=9):
#                  print(2) 
#                   i = 2+2 = 4 
                 
# i = 4 , n = 9 while(4<=9):
#                  print(4) 
#                   i = 4+2 = 6
# i = 6 , n = 9 while(6<=9):
#                  print(6) 
#                   i = 6+2 = 8 
# i = 8 , n = 9 while(8<=9):
#                  print(8) 
#                   i = 8+2 = 10
# i = 10 , n = 9 while(10<=9):
# output ==> 2,4,6,8 
                 

# # # Q.3 Write a program to find sum of even numbers from 1 to n ? 
# i = int(input("Enter your 1st number:"))
# n = int(input("Enter your last number:"))  
# sum = 0 
# while(i<=n):
#     if (i%2 == 0): 
#         sum = sum + i 
#     i = i + 1 
# print("Sum of even numbers = " , sum) 

# output ==> n = 5 ==> 2,4 ==> 2+4 = 6 
# step-1 
# i = 1 , n = 5 , sum = 0  , while(1<=5):
#                               if(1%2 == 0):
#                            i = i + 1  ==> 1 + 1 = 2 
# i = 2 , n = 5 , sum = 0  , while(2<=5):
#                               if(2%2 == 0):
#                                   sum = sum + i ==> 0 + 2 = 2 
#                            i = i + 1  ==> 2 + 1 = 3 
# i = 3 , n = 5 , sum = 2  , while(3<=5):
#                               if(3%2 == 0):
#                            i = i + 1  ==> 3 + 1 = 4 
# i = 4 , n = 5 , sum = 2  , while(4<=5):
#                               if(4%2 == 0):
#                                   sum = sum + i ==> 2 + 4 = 6 
#                            i = i + 1  ==> 4 + 1 = 5
# i = 5 , n = 5 , sum = 6  , while(5<=5):
#                                if (5%2 ==0):
#                            i = i + 1  ==> 5 + 1 = 6 
# i = 6 , n = 5 , sum = 6  , while(6<=5)

# Q.4 Write a program to find sum of digits of a given numbers ? 
# output==> i = 123 ==> 1+2+3 = 6

# i = int(input("Enter number:")) 
# sum = 0 
# while(i>0):
#     sum = sum + (i%10)
#     i = i//10 
# print("Sum of digits=" , sum) 

#write a program to check if a number is smith or not. 

# step-1 
# i = 123  , sum = 0  , while(123>0):
#                         sum = sum+ (i%10) ==> 0 + (123%10) = 3 
#                         i = i//10 ==> 123//10 ==> 12  
# i = 12  , sum = 3  , while(12>0):
#                         sum = sum+ (i%10) ==> 3 + (12%10) = 3 + 2 => 5 
#                         i = i//10 ==> 12//10 ==> 1  
# i = 1 , sum = 5  , while(1>0):
#                         sum = sum+ (i%10) ==> 5 + (1%10) = 5 + 1= 6 
#                         i = i//10 ==> 1//10 ==> 0   
# i = 0 , sum = 6  , while(0>0)
# output ==> 6 



# Q.5 Write a program to find sum of square of digits of a given numbers ? 
# output ==> i = 123 ==> 1*2 + 22 + 3*2 ==> 1+4 +9 = 14

# i = int(input("Enter Number:"))
# sum = 0 
# while(i>0):
#     sum = sum + (i%10) * ( i%10) 
#     i = i//10 
# print("Sum of Square of each digits =" , sum) 

# step -1 
# i = 123  , sum = 0  , while (123>0):
#                           sum = 0 + (123%10)*(123%10) ==> 0 + 3*3 ==> 9 
#                           i = i//10 ==> 123//10 ==> 12 
# i = 12 , sum = 9  , while (12>0):
#                           sum = 9 + (12%10)*(12%10) ==> 9 + 2*2 ==> 13 
#                           i = i//10 ==> 12//10 ==> 1
# i = 1  , sum = 13  , while (1>0):
#                           sum = 13 + (1%10)*(1%10) ==> 13 + 1*1 ==> 14 
#                           i = i//10 ==> 1//10 ==> 0  
# i = 0  , sum = 14  , while (0>0)

# Total Sum = 14 


# Q.6 Write a program to find sum of cube of digits of a given number ? 
# i = int(input("Enter number:")) 
# sum = 0 
# while(i>0):
#     sum = sum + (i%10)(i%10)(i%10) 
#     i = i//10 
# print("Sum of cube of digits = " , sum) 

# # output==> 123 ==> 1*3 + 23+ 3*3 ==> 1+ 8 + 27 = 36 

# Armstrong Number ==> if the sum of cube of digits  if a value is 
# equal to the value that type of number is armstrong number .  
# 153 ==> 1*3+ 53+3*3 ==> 1+125+27 ==> 153 


# Q.7 Write a program to check wheather a given number is armstrong number or not ? 
# i = int(input("Enter number:")) 
# orig = i 
# sum = 0 
# while(i>0):
#     sum = sum + (i%10)(i%10)(i%10) 
#     i = i//10     
# if (orig == sum):
#     print("Number is Armstrong ...") 
# else :
#     print("Number is not Armstrong ...")           

# Task ==> Write a program to find product of digits of a given number ? 
# output ==> i = 123 ==> 1*2*3 = 6 


# Q.8  Write a program to find reverse of a given number ?
# output ==> i = 123 >> 321 

# i = int(input("Enter number:")) 
# rev = 0   
# while(i>0):
#     rev = (rev*10) + (i%10) 
#     i = i//10 
# print("Reverse =" , rev) 
    
# step-1 
# i = 123  , rev = 0  , while(123>0):
#                             rev = (0*10) + (123%10) ==> 0 + 3 ==> 3  , i = 12
# i = 12  , rev = 3  , while(12>0):
#                             rev = (3*10) + (12%10) ==> 30 + 2 ==> 32 , i = 1 
# i = 1  , rev = 32  , while(1>0):
#                             rev = (32*10) + (1%10) ==> 320 + 1 ==> 321 , i =  0  
# i = 0  , rev = 321  , while(0>0)

# total reverse = 321 

# Functions ==>   
# 1 . Pre-defined functions  ==> print() , input() , .sort() , len() .....
# 2 . Manually created functions  ==> 1.def 2.function_name 3.logics 4.call the function. 

# syntax : def func_name():
#                // logics 
#          func_name() 

# Q.1 Write a program in find addition of two numbers using functions. 
# def add():
#     a = 5
#     b = 6
#     c = a + b
#     print(c)
# add()
 
#call the function  

# Task ==>  Write a program in find multiplication and subtraction  of two numbers using functions. 

# Arguments ==> These are the values which we supplied to the function to operate on . 
# Ex.>> f(x) = x**2 + 2*x + 3  
#       f(x = 2)  = 2**2 + 2*2 + 3 ==> 4 + 4 + 3 = 11  # here 2 is argument 
 

# Q.2 Write a program in find addition of two numbers using functions. 
# def gaurvit(a,b):
#     c = a + b 
#     print("Addition = " , c) 
# a = int(input("Enter number:"))
# b = int(input("Enter number:"))
# gaurvit(a,b)

# Q.3 Write a program to check even numbers using functions. ? 
# without argument 
# def oddeve(a):
#     if (a%2 == 0):
#         print("Even number...")
#     else :
#         print("odd number...")
# a = int(input("Enter number:")) 
# oddeve(a) 

# with argument 
# type -1 
# def oddeve(a):
#     if (a%2 == 0):
#         print("Even number...") 
#     else :
#         print("odd number...") 
# a = int(input("Enter number:")) 
# oddeve(a)

# type -2 
# def oddeve(a):
#     if (a%2 == 0):
#         print("Even number...") 
#     else :
#         print("odd number...") 
# r = int(input("Enter number:")) 
# oddeve(r)


# case-1   ( No Argument No Return) 
# def add():
#     a = 5
#     b = 2 
#     c = a + b 
#     print("Add = " , c) 
# add() 

# case-2  ( With Argument No Return) 
# def add(a,b) :
#     c = a + b 
#     print("Add = " , c) 
# a = 4
# b = 2 
# add(a,b) 

# case-3 (No Argument With Return) 

# def add():
#     a = 4 
#     b = 5 
#     c = a + b 
#     return c 
# x = add() 
# print("Addition = " , x) 


# case-4 (With Argument With Return)  
# def add(a,b):
#     c = a + b 
#     return c 
# a = 3
# b = 7
# p = add(a,b) 
# print("Additon = " , p) 

# Lambda Function  ==> A lambda function can take any number of arguments  but can only have one expression . 
# syntax : lambda arguments : expression   
# Ex.1 
# x = lambda a : a + 5 
# print("Total value = " , x(2))

# # Ex.2 
# x = lambda a,b : a*b
# print("Total product is =" , x(3,4))  

# # Ex.3 
# x = lambda a,b,c : a+b-c
# print("Total=" , x(4,5,6))

# Filter Function ==> The filter function returns an iterator where the items are filtered through a function to test  , if the item is accepted return true or false .  

# ages = [5,12,17,18,34,67,50] 
# def myFunc(x):
#     if (x<=18) :      
#         return True
#     else :
#         return False 

# p = list(filter(myFunc , ages))
# print(p)  #output will be in list form 
# for x in  p :
#    print(x , end= " ") 


#Map Function()  ==> The map() executes a specified function for each item in a iterable. The item is sent to the function as parameters. 

# a = ["3" , "45" , "869"] 

# print(a[2]) 
# a[2] = a[2] + 1  #show error 

# method -1 

# for i in range(len(a)):
#     a[i] = int(a[i])

# a[2] = a[2] + 1 
# print(a)

# method -2 (by using map function)
# b = list(map(int , a))  
# print(b) 
# b[2] = b[2] + 1 
# print(b[2]) 

# Example -2    
# a = [1,2,3,4,5]
# def squ(a):
#     return a*a 

# square = list(map(squ, a)) 
# print(square)

# # Example -3 
# a = [1,2,3,4,5] 
# square = list(map(lambda x : x*x , a)) 
# print(square) 

# # Example -4 
# def squ(a):
#     return a*a
# def cube(a):
#     return a*a*a 

# func = [squ , cube] 
# for i in range(15):
#     val = list(map(lambda x : x(i) , func)) 
#     print(val)  

# Reduce Function() ==>  The reduce function is used to apply a perticular function passed in its argument to all of the list elements mentioned in the sequence passed along . This function is defined in "functools" module . At first step , first two elements of sequence are picked and the result is obtained . 

# # Ex.1 
# from functools import reduce 
# def myFunc(a,b):
#     return a + b 

# val = [1,2,3,4,5] 
# add = reduce(myFunc , val) 
# print("Addition = " , add) 

# # step-1 >> 1+2 = 3 
# step-2 >> 3 + 3 = 6 
# step-3 >> 6 + 4 = 10 
# step -4 >> 10 + 5 = 15 


# String ==> 
# 1. Identification = '' , "" , '''''' 
# 2. Immutable datatype ==> we cannot change or update at a runtime . 
# 3. indexing start from 0 , length start from 1 
# 4. forward indexing start from 0 and backward indexing start from -1 . 

# Ex. 
# a = "sam" , '12' , '''mohit''' 

# '''this is my code''' ==> docstring comment 

# a = '''this is my code ''' 
# print(a) 

# a = "sam" 
# print(a[2])
# print(a[-1])

# Initializing and priniting a string 
# a = "rahul" 
# for i in a : 
#     print(i , end = "") 

# Properties 
# 1 . Concatenation 
# a = 'Good' + 'Morning' 
# a = '12' + '34' 
# print(a) 

# 2. Replication 
# a = 3*"hi" 
# print(a) 

# String Slicing ==> 
# syntax ==> [start indexvalue : (last endexvalue+1)]

# a = "Good Morning" 
# print(a[0:5])  #method-1
# # print(a[:4])   #method -2 
# print(a[9:12])  
# print(a[9:])  
# print(a[:]) 


# Task ==> Extract morning from a variable ? 
# print(a[5:]) 


# 3 . len()  
# a = "sam" 
# print(len(a)) 

# 4 . Capitalize () 
# a = "ram rahul" 
# print(a.capitalize()) 

# Q.1 Write a program to find reverse of a string ?
# a = "sam" 
# print(a[-1::-1])

# Q.2 Write a program to check if a string is palindrome or not ? 
# a = "kasak" 
# b = a[-1::-1] 
# if (a == b):
#     print("Palindorme String") 
# else : 
#     print("Not Palindorme")  


# # 5 . find () 
# a = "sama" 
# b = "a" 
# print(a.find(b , 0 ,-1)) 

# 5 . lower() 
# a = "SAM KUMAR" 
# b = a.lower()  
# print(b) 

# 6 . upper() 
# a = "ram kumar" 
# b  = a.upper() 
# print(b) 

# 7 . isalnum() 
# a = "4" 
# print(a.isalnum()) 

# # 8 . isdigit() 
# a = "sam12343" 
# a = "577" 
# print(a.isdigit()) 
 
# List ==> List is a collection of different values or different type of items . 
# Elements separated with commas and indexing start from 0 and length start from 1 . and Identification = []   >>>(square brackets)
# List is a mutable datatype ==> mutable means we can change or update at a run time .  

# Example 
# a = ['sam' , 45 , 'mohit' , 98.56] 
# print(a[1])  
# # slicing 
# print(a[0:]) 
# print(a[:]) 
# print(a[1:3]) 
# print(a[:3]) 

# # Mutable type 
# a = ['sam' , 45 , 'mohit' , 98.56]  
# print(a[1]) 
# a[1] = 60
# print(a) 


# # List traversal 
# a = ['sam' , 45 , 'mohit' , 98.56]  
# # method -1 
# for i in a : 
#     print(i , end=" ") 

# # method -2 
# for i in range(len(a)):
#     print(a[i]) 

# Pre-defined functions in list 
# 1 . max() >> This function is used to find max value present in the list. 
# Example- 1 

# a = [10,20,30,40,50] 
# b = max(a) 
# print("Max number is =" , b)  

# Example -2 
# a = ["ram" , "shyam"] 
# b = max(a) 
# print(b) 

# 2 . min() >> This function is used to minimum value present in the list . 
# Example -1 
# a = [10,20,30,40,50] 
# b = min(a) 
# print("Minimum number is =" , b)  

# Example -2 
# a = ["ramuu" , "shyam"] 
# b = min(a) 
# print("minimum number is =" , b) 

# 3 . append() >> This  function is used to add an element in the last indexing of container . 
# syntax >> list.append(obj) 
# Example 
# a = ['sam' , 98 , 'mohit' , 78.43] 
# # print(a) 
# a.append("preeti") 
# print(a)  

# Q.1 Write a program to implement append function . 
# a = []  
# for i in range(4):
#     x = input("Enter your items:") 
#     a.append(x) 
# print(a) 

# 4 . count() >> This method is used to count the frequencey of a given object . 
# syntax : list.count(obj) 
# Example  
# a = ['sam' , 89 , 'rahul' , 89 , 'mohit' , 89]
# x = a.count(89) 
# print("Total frequencry is =" ,x)   

# Q.1 Write a program in which implement count() ? 
# a = [] 
# for i in range(5): 
#     x = input("Enter item:") 
#     a.append(x) 
# print(a) 
# y = input("Enter your item whose frequency you want:") 
# f = a.count(y) 
# print("Total frequencey is =" , f) 


# 5. index()  >> This function is used to find the index of the object/element . This function returns the first index of the object if it is found otherwise it returns an exceptions showing that the element is not found . 
# syntax : list.index(obj) 

# Example 
# a = ['sam' , 90 , 'rahul' , 'kriti' , 'piyush' , 'kriti'] 
# x = a.index('kriti') 
# print("Index of kriti = " , x) 

# 6. insert(index , object) >> This function is used to insert an object at the given indexing . 
# syntax : list.insert(index , object) 

# Example 
# a = [5 , 'sam' , 'kriti'] 
# # print(a) 
# a.insert(2, "rahul") 
# print(a) 

# 7 . Remove () >> This method is used to delete an object from the given list . 
# It remove the first occurance of the list . 

# syntax : list.remove(obj) 
# Example 
# a = [5 , 'sam' , 'kriti' , 'piyush' , 'kriti'] 
# print(a) 
# a.remove('kriti') 
# print(a) 

# 8. Reverse() >> This function is used to reverse an element present in the list . 
# syntax : list.reverse()
# Example 
# a = [5 , 'sam' , 'kriti'] 
# a.reverse() 
# print(a)  


# Q.1 Write a program in which we implement reverse() function . ? 
# a = [] 
# for i in range(3):
#     x = input("Enter item:") 
#     a.append(x) 
# print(a) 
# a.reverse() 
# print(a) 

# 9 . pop() >> This  function is used to delete the last element from the list . 
# syntax : list.pop() 
# Example 
# a = [5 , 'sam' , 'kriti'] 
# a.pop() 
# print(a) 
# a.pop() 
# print(a) 

# Question . 1  Program to find sum of elements of the list ?   
# a = [] 
# size = int(input("Enter size:")) 
# for i in range(size):
#     val = int(input("Enter number:")) 
#     a.append(val) 
# print(a) 
# sum = 0 
# for i in range(size):
#     sum = sum + a[i]  
# print("Sum of list elements = " , sum) 

# Q.2 Write a program who count total number of odd and total number of even in the list ? 
# a = [] 
# size = int(input("Enter number:")) 
# for i in range(size):
#     val  = int(input("Enter number:")) 
#     a.append(val) 
# print(a) 
# odd = 0 
# even = 0 
# for i in range(size):
#     if (a[i]%2 == 0):
#         even = even + 1 
#     else : 
#         odd = odd + 1  
# print("Total even  = " , even , "Total odd  = " , odd) 


# Q.3 Write a program who find maximum number in the list ? 
# a = [] 
# size = int(input("Enter size:")) 
# for i in range(size):
#     val = int(input("Enter number:")) 
#     a.append(val) 
# print(a) 
# max = a[0] 
# for i in range(size):
#     if(a[i]>max):
#         max = a[i]  
# print("Maximum number is =" , max) 

# Task.1 Write a program who find minimum number in the list ? 
# Task.2 Write a program who find minimum and second minimum number in the list ? 


# Tuple >> A tuple is a collection of items which is ordered and unchangable . Tuple Identification is = () . Indexing start from 0 and length start from 1 . 

# Example 
# a = (34 , 'sam' , 89.60 , 'mohit') 

# Q.1 convert this >> 
# (34 , 'sam' , 89.60 , 'mohit')  ==> (34 , 'sam' , 'rubi' , 'mohit') 

# a = (34 , 'sam' , 89.60 , 'mohit') 
# a[2] = "rubi" 
# print(a) 
# b = list(a) 
# print(b) 
# b[2] = "rubi"  
# print(b) 
# c = tuple(b)  
# print(c) 


# Creating tuple from Existing Sequences 
# a = tuple('world') 
# print(a)  


# Traversing Tuple 
# a = (1,2,3,4) 
# a = (1 , "sam" , 67.90 , "mohit") 
# method -1 


# for   i in a :
#     print(i) 
    # print(i , end = "") 


# method - 2 
# for i in range(len(a)):
#     print(a[i]) 

# joining tuple 
# a = (1,2,3,4) 
# b = (5,6,7) 
# c = a + b 
# print(c) 


# Repeating or Replicating Tuples
# a = (1,2,3) 
# b = a*3 
# print(b) 


# Slicing in tuple 
# a = (10,20,30,40,50,60,70) 
# b = a[3:5] # by default step value = 1 
# print(b)  

# b = a[0:5:3] #  here our step value = 2 
# print(b) 


# Pre-defined functions in tuple 
# 1 . len() >> This function returns length of the tuple . 
# syntax :  len(tuple) 

# Example 
# a = ('sam' , 'rohan' , 200 , 80.76) 
# b = len(a) 
# print("Total length = " , b) 
 

# 2 . max()  >> This function returns max value of the tuple . 
# syntax : max(tuple) 
# a = (10,32,20,55,90,65) 
# b = max(a) 
# print(b) 

# 3. min()  >> This function returns minimum value of the tuple . 
# syntax : min(tuple) 
# Example 
# a = (10,3,5,7,67,21) 
# b = min(a) 
# print("Minimum number is = " , b) 

# 4. index () >> It returns the index value of an existing element in tuple .  
# syntax : tuple.index(obj) 
# Example 
# a = (10 , 20 , 30) 
# b = a.index(20) 
# print(b) 


# Task -1  Write a user defiend tuple program ? 
# a = [] 
# size = int(input("Enter size :")) 
# for i in range(size):
#     val = input("Enter number:")
#     a.append(val) 
# print(a) 
# b = tuple(a) 
# print(b) 



# 5. count()  >> This function returns the frequencey of a given element . 
# syntax :  tuple.index(obj) 

# Example 
# a = (10,20,30,20,30,20,20) 
# b = a.count(20) 
# print(b) 

# Creating tuple from keys of a dictionary  
# a = tuple({1:"p" , 2 : "q"}) 
# print(a) 


# Tuple Maipulation 
# 1 . change tuple values  >> tuple => list => element assign => tuple 


# 2 . check if item Exists  >>  To determine if a specified item is present in a tuple we use 'in' keyword . 
# Example 
# a = ('sam' , 'rohan' , 'rahul' , 'kriti') 
# if 'kriti' in a :
#     print("yes , the Element is present in the tuple . ") 
# else : 
#     print("No , The Element is not present in the tuple .") 

# 3 . Delete tuple Elements >> Removing individual element of the tuple is not possible . To remove entire tuple , just use the del statement .  

# a = ('sam' , 'rohan' , 78 , 'kriti') 
# del (a) 
# print(a) 

# Q.1 What is statement ? 
# Q.2 Difference between List And Tuple ? 
# Q.3 What is real life usecase of list and tuple  ? 
# Q.4 What is local variable and global variable ? 
# Q.5 What is difference between Argument And Parameter ?  




# Dictionary >> A dictionary is a collection which is unordered , changable and unindexed . In python , dictionaries are written with curly brackets{} and they have keys and values means dictionary contains two things . 1 . key 2 . value 

# Example 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# print(a) 

# Accessing Items 
# We can access the items of a dictionary by referring to its key name  inside square brackets . 

# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# b = a["model"] 
# print(b) 

# get() 
# b = a.get("year") 
# print(b) 

# Loop through a dictionary 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# for i in a :     #Extract all the keys 
#     print(i) 

# for i in a :        #Extract all the values 
#     print(a[i])

# for i in a.values():  #Extract all the values 
#     print(i) 

# for x,y in a.items():   #Extract keys and values 
#     print(x,y) 

# Change values in dictionary >> We can change the value of a specific item by referring to its key name  .
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022}  
# a['year'] = 2023 
# print(a) 

# Checking whether a key exists in the dictionary 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022}  
# if "model" in a : 
#     print("yes  , the element is present...") 
# else : 
#     print("no , the element is not present ....") 


# Adding a new element in dictionary 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# a['km_driven'] = 50000  
# print(a) 

# Pre-defined functions in dictionary 
# 1 . len() 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# x = len(a) 
# print("Total length = " , x) 

# 2 . Removing Items 
# (a) pop() 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# print(a) 
# a.pop("model") 
# print(a) 

# (b) . popitem() >> This function removes the last element of the dictionary  . 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# print(a)
# a.popitem() 
# print(a)
# a.popitem() 
# print(a) 

# (c) . del 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022}  
# del a["model"] 
# del a       # to delete whole dictionary 
# print(a) 

# (d) . clear() 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# a.clear() 
# print(a) 

# (3) copy() 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# x = a.copy() 
# print(x) 

# (4) fromkeys() >> This function returns a dictionary with the specified keys and the values . 
# a = ('firstkey' , 'secondkey' , 'thirdkey') 
# b =  0  
# c = dict.fromkeys(a,b) 
# print(c)  

# (5) . setdefault() 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022} 
# x = a.setdefault("color" , "White") 
# a['color'] = 'white' 
# print(a) 

# (6). update() 
# a = {"brand" : "Kia" , "model":"celtos" , "year" : 2022 , "color" : "white"} 
# # print(a) 
# a.update({"color": "black"}) 
# print(a) 


# Q.1 Write a Python program to sort (ascending and descending) a dictionary by value.
# import operator
# a = {1: 2, 3: 4, 4: 3, 2: 1, 0: 0}
# print('Original dictionary : ',a)
# b = dict(sorted(a.items(), key=operator.itemgetter(1)))
# print('Dictionary in ascending order by value : ',b)
# c = dict( sorted(a.items(), key=operator.itemgetter(1),reverse=True))
# print('Dictionary in descending order by value : ',c)


# Q.2 Write a Python script to concatenate the following dictionaries to create a new one. 
# a={1:10, 2:20}
# b={3:30, 4:40}
# c={5:50,6:60}
# d = {}
# for i in (a, b, c): d.update(i)
# print(d)


# sets  >>>  Set is a collection of items which is unordered , unchangable and unindexed . 
# Identification = {} #curly brackets 
# Example 
# a = {"Good" , "bad" , "Good"} 
# print(type(a)) 
# print(a) 

# typecasting list to set 
# a = set(["mohit" , "sam" , "raj"]) 
# print(a) 

# Adding element to the set 
# a = set(["mohit" , "sam" , "raj"]) 
# a.add("Rahul")
# print(a)  

# PYTHON Program to demonstrate differences between normal and frozen sets 
# a = set(["a" , "b" , "c"]) 
# a.add("d") 
# print(a) 

# a = frozenset(["a" , "b" , "c"])
# a.add("e") 
# print(a) 

# A python program to demonstrate adding elements in a set 
# a = {'mohit' , 'rahul' , 'sam'} 
# a.add('Keshav') 
# print(a) 

# Adding element to the set using iterator 
# for i in range(1,4):
#     a.add(i) 
# print(a) 

# Python Program to demonstrate union of two sets 
# a = {"sam" , "rahul" , "mohit"} 
# b = {"Karan" , "pooja"} 
# c = a.union(b) 
# print(c) 

# # # union using "|" operator 
# c = a|b 
# print(c) 

# Python program to demonstrate intersection of two sets 
# a = {'mohit' , 'sam' , 'pooja' , 'rohan'} 
# b = {'pooja' , 'rohan' , 'Kriti'} 
# c = a.intersection(b) 
# print(c) 

# Intersection using  "&" operator 
# c = a&b 
# print(c) 

# Difference of two sets using Difference() function
# a = {'mohit' , 'sam' , 'pooja' , 'rohan'} 
# b = {'pooja' , 'rohan' , 'Kriti'} 
# c = a.difference(b)  #a-b = a and not in b 
# d = b.difference(a)  #b-a = b and not in a 
# print(c)   #'sam' , 'mohit' 
# print(d)   #kriti 

# Python program to demonstrate clearing of set 
# a = {'mohit' , 'sam' , 'pooja' , 'rohan'} 
# print(a) 
# a.clear() 
# print(a) 

# Exception Handling in Python  
# while(True):
#     print("Press q to exit") 
#     a = input("Enter number:")
#     if (a=='q'):
#         break 
#     try : 
#         print("OK , continue...")
#         a = int(a) 
#         if (a>7):
#             print("Your entered number is greater than 7")
#     except Exception as e : 
#         print("Please enter a valid number...")
# print("Thanks for playing this game!!!")


# try & except Example 
# try:
#     a = int(input("Enter number:")) 
#     b = 5 + a 
#     print(b) 

# except Exception as e : 
#     print("Exception occured....")
#     print(e) 

# print("Thanks for playing this game!!!")

# except Error Example 
# try : 
#     a = int(input("Enter number:")) 
#     b = 5 /a 
#     print(b) 
# except ValueError as e : 
#     print("Please Enter a valid number...") 
# except ZeroDivisionError as e : 
#     print("Please don't pass zero...") 
# print("Thanks for playing this game!!!")

# # raise 
# def increment(num):
#     try : 
#         return int(num)+ 1 
#     except :
#         raise ValueError("Please Enter a valid number...")
# a = increment("f") 
# print(a) 

# try with finally 
# try : 
#     i = int(input("Enter number:")) 
#     c = 1/i 
#     print(c) 
# except Exception as e : 
#     print(e) 
# finally : 
#     print("We are done...") 

# (if _name_ == '_main_' in python) ==> 
# _name_ evaluates to the name of the module in python from where the program is run . If the module is being run directly from the command line , the _name_ is set to the string "_main_" . Thus this behaviour is used to check wheather the module is run directly or imported to another file 


# opps 

# Define a class
# class Car:
# # Constructor (_init_) to initialize the object
#     def _init_(self, make, model, year):
#         self.make = make
#         self.model = model
#         self.year = year


# # # Method to display the car details
#     def display_info(self):
#         print(f"Car Details: {self.year} {self.make} {self.model}")

# # # Creating objects of the Car class
# car1 = Car("Toyota", "Corolla", 2020)
# car2 = Car("Honda", "Civic", 2022)

# # # Accessing the method of the class using the objects
# car1.display_info()  # Output: Car Details: 2020 Toyota Corolla
# car2.display_info()  # Output: Car Details: 2022 Honda Civic``