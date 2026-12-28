# # import pandas
# # print("pandas version:", pandas.__version__)
import functools
import re
import time
from importlib.resources import Package
from os import name
from typing import overload, cast

# # a=1
# #a=1.1
# # a = complex(1, 2)
# # b=True
# # c= "Sjamlar"
# # d= None
# # print(a,b,c,d)

# # print(type(a), type(b), type(c), type(d))


# # list =- is an ordered collection of items which can be of different data types. Lists are mutable, meaning that their contents can be changed after they are created. In Python, lists are defined using square brackets [] and can contain elements separated by commas.
# # list1 = [8, 2.2, [-4,5],["apple", "banana"], True, None]
# # print(list1)

# # tuple- is an ordered collection of data with elements separated by a comma and enclosed within parentheses.tuples are immutable, meaning that their contents cannot be changed after they are created. In Python, tuples are defined using parentheses () and can contain elements of different data types.
# # tuple1 = (8, 2.2, (-4,5),("apple", "banana"), True, None)
# # print(tuple1)

# # Mapped data: dict

# # dict: A dictionary is an unordered collection of key-value pairs, where each key is unique and maps to a specific value. Dictionaries are mutable, meaning that their contents can be changed after they are created. In Python, dictionaries are defined using curly braces {} and can contain elements separated by commas, with each key-value pair separated by a colon.

# # dict1 = {"name": "Sjamlar", "age": 25, "city": "New York", "is_student": True}
# # print(dict1)


# n = 15
# m = 7
# ans1 = n+m
# print("Addition of",n,"and",m,"is", ans1)
# ans2 = n-m
# print("Subtraction of",n,"and",m,"is", ans2)
# ans3 = n*m
# print("Multiplication of",n,"and",m,"is", ans3)
# ans4 = n/m
# print("Division of",n,"and",m,"is", ans4)
# ans5 = n%mrc
# print("Modulus of",n,"and",m,"is", ans5) cfvśscfdAASZZS
# ans6 = n//m
# print("Floor Division of",n,"and",m,"is", ans6)


# Typecasting: Conversion of one data type to another data type is called typecasting. In Python, we can perform typecasting using built-in functions like int(), float(), str(), tuple(), dict() etc.
# 2 types of Typecasting:
# 1. Explicit Typecasting: In explicit typecasting, we manually convert one data type to another using built-in functions. For example, we can convert a float to an integer using the int() function.
# 2. Implicit Typecasting: In implicit typecasting, Python automatically converts one data type to another without any manual intervention. This usually happens when we perform operations on different data types, and Python promotes the lower data type to a higher data type to avoid data loss.
# Example of explicit casting:
# string="15"
# number=7
# string_number = int(string) # will throw an error if the string is not a  valid integer
# sum= number+string_number
# print("The sum of", number, "and", string_number, "is", sum)


# a= 5 # automatically converts
# print(type(a))
# b=3.0
# print(type(b)) #automatically converts to float
# c= a+b
# print(type(c)) #automatically converts to float as it is a float addition


# taking input from the user using input() function. The input() function takes input from the user as a string and returns it. We can then convert the input to the desired data type using typecasting.
# variable = input("Enter a number: ")
# variable = int(variable) # typecasting to integer
# variable=float(variable) # typecasting to float
# variable = input("Enter your name: ")
# print("Hello", variable, "Welcome to Python programming!")


# strings: anything that is enclosed between single quotes (' ') or double quotes (" ") is called a string. Strings are used to represent text data in Python. They can contain letters, numbers, symbols, and whitespace characters. Strings are immutable, meaning that their contents cannot be changed after they are created. In Python, strings can be defined using single quotes, double quotes, or triple quotes for multi-line strings.

# name=input("Enter your name: ")
# print("Hello", name, "Welcome to Python programming!")

# Multiline Strings
# a = """Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna aliqua."""
# print(a)


# Accessing Characters of a String
# # In Python, string is like an array of characters. We can access individual characters of a string using indexing. The index of the first character is 0, the second character is 1, and so on. We can also use negative indexing to access characters from the end of the string, where the last character has an index of -1, the second last character has an index of -2, and so on.
# name="Shankar"
# # print(name[0])

# # Looping through strings
# # We can loop through strings using a for loop. In each iteration of the loop, we can access individual characters of the string using indexing. We can also use the len() function to get the length of the string and loop through it using a range() function.

# for character in name:
#     print(character)


# # String Slicing
# Length of a string  

# We can find the length of a string using the len() function. The len() function takes a string as an argument and returns the number of characters in the string, including whitespace characters.

# fruit="Mango"
# len1 = len(fruit)
# print("The length of the string is:", len1)


# String as an array: A string is essentially a sequence of characters, and we can treat it like an array of characters. We can access individual characters of a string using indexing, just like we do with arrays. We can also use slicing to extract a portion of the string.
# pie = "Apple Pie"
# print(pie[:5]) # Accessing the first character of the string
# print(pie[6]) # Accessing the second character of the string


# pie = "ApplePie"
# print(pie[:5])      #Slicing from Start
# print(pie[5:])      #Slicing till End
# print(pie[2:6])     #Slicing in between
# print(pie[-8:])     #Slicing using negative index

# name = "Shankar"
# print(name[-4:-2]) 

# # Strings are arrays and arrays are iterable. Thus we can loop through strings.
# alphabets = "abcdefghijklmnopqrstuvwxyz"

# for i in alphabets:
#     print(i)



#string Methods: Python provides a wide range of built-in string methods that allow us to manipulate and perform operations on strings. Some commonly used string methods include:

# str1 = "Hello, World!"
# print(str1.upper())  # Converts the string to uppercase
# print(str1.lower())  # Converts the string to lowercase

# strip () method removes any white space before and after the string. It does not remove white space in between the string.
# str2 = "Hello, World!"
# print(str2.strip())  # Removes leading and trailing whitespace

#rstrip() method removes any white space before the string. It does not remove white space in between the string.
# print(str2.rstrip("!"))  # Removes trailing

# replace() method replaces all occurences of string with another string. It does not change the original string, but returns a new string with the replacements made.

# str = "Silver Spoon"
# print(str.replace("Silver", "Golden"))  # Replaces "Silver" with "Golden"

# split() method splits the string at the specified separator and returns the separated strings as list items

# str="Silver Spoon"
# print(str.split(" "))  # Splits the string at the space character and returns a list of words

# capitalize() method capitalizes the first character of the string and converts all other characters to lowercase.The string has no effect if the first character is already uppercase

# str="HelloShnka"
# print(str.capitalize())  # Capitalizes the first character of the string and converts all other characters to lowercase


# center() method aligns the string to the center as per the parameter given by the user.

# str = "Welcome to the console!!"
# print(str.center(50))

# We can also provide the padding character. It will fill the rest of the fill characters with the specified character. 


# count() method returns the number of times the given value has occurred within the given string

# str2= "Hello, World! Hello, Python!"
# print(str2.count("H"))  # Counts the number of occurrences of "Hello" in the string


# endswith() method checks if the string ends with the specified value. It returns True if the string ends with the specified value, and False otherwise.

# str1 = "Welcome to the console!!"
# print(str1.endswith("!!"))  # Checks if the string ends with "!!"

# We can also check for a value in between the string by providing start and end index positions.

# str1 = "Welcome to the console!!"
# print(str1.endswith("to", 4, 10))  # Checks if the string ends with "to" between index 0 and 10

# find() method searches for the first occurrence of the specified value in the string and returns its index position. If the value is not found, it returns -1.
# str1 ="He's name is Dan. He is an honest man"
# print(str1.find("is"))  # Searches for the first occurrence of "is" in the string and returns its index position
# As we can see this method is somewhat similar to the index() method. The major differences being that index() raises an exception if value is absent whereas find() does not

# str1 = "He's name is Dan. He is an honest man."
# print(str1.find("Daniel"))


# index() method searches for the first occurrence of the specified value in the string and returns its index position. If the value is not found, it raises a ValueError exception.
# str1 = "He's name is Dan. Dan is an honest man."
# print(str1.index("Dan"))

# As we can see, this method is somewhat similar to the find() method. The major differences being that index() raises an exception if value is absent whereas find() does not.

# str1 = "He's name is Dan. He is an honest man."
# print(str1.index("Daniel"))  # Raises a ValueError exception since "Daniel" is not found in the string


# isalnum() method returns true only if the entire string only consist of A-Z, a-z, 0-9.If any other characters or punctuations are present, then it returns false.
# str1 = "WelcometotheConsole"
# print(str1.isalnum())  # Returns False since the string contains spaces and punctuation


# isalpha() method returns true only if the entire string only consist of A-Z, a-z. If any other characters or punctuations or numbers are present, then it returns false. 
# str1 = "Welcome"
# print(str1.isalpha())  # Returns True since the string only contains alphabetic characters


# islower() methods returns true if all the characters in the string are lower case, else it returns false.

# str1 = "hello world"
# print(str1.islower())  # Returns True since all the characters in the string are lowercase


# isprintable() method returns true if all the characters in the string are printable, if not then it will return false.

# str1= "We wish you a PHD programming success in career"
# print(str1.isprintable())  # Returns True since all the characters in the string are printable


# isspace() method returns true only and only if the string contains white spaces, else returns false.

# str1 = "   " #using spacebar
# print(str1.isspace())  # Returns True since the string contains only whitespace characters

# str2 = "     " #using tab
# print(str2.isspace())  # Returns True since the string contains only whitespace characters


# istitle() method returns true only if the first letters of each word of the string is capitalized, else it returns false.
# str1 = "Welcome To The Console"
# print(str1.istitle())  # Returns True since the first letters of each word in the string are capitalized

# str2 = "To kill a Mocking bird"
# print(str2.istitle())

# isupper() method returns true if all the characters in the string are upper case, else it returns false.

# str1 ="DOCTORATE OF PHILOSOPHY"
# print(str1.isupper())  # Returns True since all the characters in the string are uppercase

# startswith() the endswith() method checks if the string with a given value. If yes then return True, else return False

# str1 = "WORLD HEALTH ORGANIZATION" 
# print(str1.isupper())


# swapcase() method changes the character casing of the string. Upper case are converted to lower case and lower case to upper case.

# str1 = "I will earn a PHD in programming"
# print(str1.swapcase())  # Changes the character casing of the string

# title() method capitalizes each letter of the word within the string.
# str1 = "i will earn a phd in programming"
# print(str1.title())  # Capitalizes each letter of the word within the string



# if-else Statements : Sometimes the programmer needs to check the evaluation of certain expressions whetehr the experession(s) evaluate to true or false. If the expression evaluates to False, then the program execution follows a different path than it would have the expression had evaluated to True.

# Based on this, the conditional statements are further classified into following types:
# 1. if
# 2. if-else
# 3 if-else-elif
# 4 nested if-else-elif


# An if ....else statements evaluate like this
# if the expression evaluates to True, then the code block within the if statement is executed. If the expression evaluates to False, then the code block within the else statement is executed.

# applePrice = 210
# budget=200
# if(applePrice<=budget):
#     print("You can buy the apple")
# else:
#     print("You cannot buy the apple")



# elif statements- the proogrammer may want to evaluate more than one condition, this can be done using the elif statement.
# Working of an elif statement- execute the block of code inside the if statement if the initial expression evaluates to True.After execution return to the code out of the if block
# Execute the block of code inside the first elif statement if the expression inside it evaluates True.After execution return to the code out of the if block
# Execute the block of code inside the second elif statement if the expression inside it evaluates True.After execution return to the code out of the if block
# Execute the block of code inside the nth statement if the expression inside it evalutes True. After execution return to the if block
# Execute the block of code inside else statement if none of the expression evaluates to True. After execution return to the code out of the if block.

# num =0
# if(num<0):
#     print("The number is negative")
# elif (num==0):
#     print("The number is zero")
# else:
#     print("The number is positive")

# Nested if Statements 
# We can use if, if-else, elif statements inside another if, if-else, elif statements. This is called nested if statements. The inner if statement is executed only if the outer if statement evaluates to True.

# num = 18
# if(num<0):
#     print("The number is negative")
# elif(num>0):
#     if(num<=10):
#         print("The number is between 1 and 10")
#     elif(num>10 and num<=20):
#         print("The number is between 11 and 20")
#     else: 
#         print("The number is greater than 20")
# else:
#         print("The number is zero")


# Exercise
# Create a python program capable of greeting you with Good Morning, Good Afternoon and Good Evening.Your program should use time module to get the current hour.
# import time
# current_hour = time.localtime().tm_hour
# if current_hour < 12:
#     print("Good Morning")
# elif current_hour < 18:
#     print("Good Afternoon")
# else:
#     print("Good Evening")


# Match Case Statements To implement switch case like characteristics very similar to if-else functionality, we use a match case in python. 
# A match statement will compare a given variable's value to ddifferent shapes, also referred to as pattern. The main idea is to keep on comparing the variable with all the present pattern until it fits into one.
# The match case consist of three main entities.
# 1. The match keyworkd
# 2. One or more case clauses.
# 3. Expression for each case

# The case clause consist of a pattern to be matched to the variable, a condition to be evaluated if the pattern matches and a set of statements to be executed if the pattern matches

# match variable_name:
#     case 'pattern1': // statement
#     case 'pattern2': // statement
#     ....
#     case 'patternN': // statement





# x= 4
# # x is the variable to match
# match x:
#     case 1:
#         print("x is 1")
#     case 2:
#         print("x is 2")
#     case 3:
#         print("x is 3")
#     case 4:
#         print("x is 4")
#     case _:
#         print("x is something else")


# x = 4
# # x is the variable to match
# match x:
#     # if x is 0
#     case 0:
#         print("x is zero")
#     # case with if-condition
#     case 4 if x % 2 == 0:
#         print("x % 2 == 0 and case is 4")
#     # Empty case with if-condition
#     case _ if x < 10:
#         print("x is < 10")
#     # default case(will only be matched if the above cases were not matched)
#     # so it is basically just an else:
#     case _:
#         print(x)



# Introduction to Loops

# for loop can iterate over a sequence of iterable objects in python. Iterating over a sequence is nothing but iterating over strings, lists, tuples sets and dictionaries.

# name = "Shankar"
# for i in name:
#     print(i, end=" ,") # end parameter is used to print the output in the same line. By default, it is set to "\n" which means new line. We can change it to any other character or string.

# iterating over list
# colors =["Red", "Green", "Blue", "Yellow"]
# for color in colors:
#     print (color, end=" ,") # end parameter is used to print the output in the same line. By default, it is set to "\n" which means new line. We can change it to any other character or string.    
#     for i in color:
#         print(i, end=" ,")

# range() function what if we don not want to iterate over a sequence? what if we want to use for loop for a specific number of times?

# for k in range(5):
#     print (k)
  
# for k in range(1, 12, 3):
#   print(k)


# while loops executes statements as long as the given condition evaluates to True. The while loop is used when we do not know the number of iterations in advance. The while loop consists of a condition and a block of statements. The condition is evaluated before each iteration. If the condition evaluates to True, the block of statements is executed. If the condition evaluates to False, the loop terminates and the program continues with the next statement after the loop.

# count =5
# while (count>0):
#     print(count)
#     count -=1
# Here the count variable is set to 5 which decrements after each iteration. Depending upon the while loop condition we need to either increment or decrement the counter variable or the loop will continue for ever


# Else with while loop
# We can even use the else statement with the while loop.essentially what the else statement does is that as soon as the while loop condition becomes false, the interpreter comes out of the while loop and the else statement is executed

# x=5
# while (x>0):
#     print(x)
#     x -=1
# else:
#     print('counter is 0')


# break statement enables a program to skip over a part of the code. A break statement terminates the very loop it lies within.

# for i in range(1,101,1):
#     print(i,end="")
#     if(i==50):
#         break
#     else:
#         print("Shankar ",end="")
# print("Loop terminated at 50")



# continue statement skips the rest of the loop statements and causes the next iteration to occur
# for i in [2,3,4,6,8,0]:
#     if (i%2!=0):
#         continue
#     print(i)

# Python functions is a block of code that performs a specific task whenever it is called. In bigger programs, where we have large amounts of code, it is advisable to create or use existing functions that make the program flow organized and neat. 
# There are two types of functions:
# 1. Built-in functions: These are the functions are defined and precoded in pythn. Some examples of built-in functions are as len(), print(), input(), type(), range(), etc.
# 2. User-defined functions: We can create function to perform specific tasks as per our needs. Such functions are called user-defined functions.
    # Syntax of a function:
    # def function_name(parameters):
    #     pass
    #     # code and statements.
# Create a function using the def keyword, followed by a function name, followed by a paranthesis (()) and a colon(:).
# Any parameters and arguments should be placed within the parentheses.
# Rules to naming function are similar to that of naming variables.
# Any statements and other code within the function should be indented.


# def name(fname, lname):
#     print("Hello", fname, lname, "Welcome to Python programming!")
# name("Shankar", "Pandey")

# There are four types of argument that we can provide in a function:
# 1. Default Arguments: We can provide  a default value while creating a function. This way the function assumes a default value even if a value is not provided in the function call for that argument.
# def name(fname, mname="Jhon", lname= "whatson"):
#     print("Hello", fname, mname, lname)
# name("Shankar")

# keyword arguments: We can provide arguments with key = value, this way the interpreter recognizes the arguments by the parameter name. Hence, the order in which the arguments are passed does not matter.
# def name(fname, mname, lname):
#     print("Hello", fname, mname, lname)
# name(mname="Jhon", lname="whatson", fname="Shankar")

# Required Arguments: In case we do not pass the arguments with a key = value syntax, then it is necessary to pass the arguments in the correct positional order and the number of arguments passed should match with actual function definition. 
# Example 1 : When number of arguments passed does not match to the actual function definition. 
# def name(fname, mname, lname):
#     print("Hello", fname, mname, lname)
# name (mname="Peter", lname="Wesker", fname="Jade") # This will throw an error since the number of arguments passed does not match with the actual function definition.

# Example 2: When number of arguments passed matches to the actual function definition. 
# def name(fname, mname, lname):
#     print("Hello", fname, mname, lname)
# name("Peter", "Ego", "Quill")

# Variable-length arguments: Sometimes we may need to pass more arguments thn those defined in the actual function. This can be done using variable-length arguments.
# There are two ways to achieve this:

# Arbitrary Arguments: While creating a function, pass a * before the parameter name while defining the function. The function accesses the arguments by processing them in the form of tuple. 

# Example:
# def name(*name):
#     print("Hello", name, "Welcome to Python programming!")  


# def average(a=3,b=7):
#     print("The average is:", ((a+b)/2))


# average(b=6)


# PythonLists: Lists are ordered collection of items which can be of different data types. Lists are mutable, meaning that their contents can be changed after they are created. In Python, lists are defined using square brackets [] and can contain elements separated by commas.

# lst1 =[1,2,3,4,5,6,7,8,9,10]
# lst2 = ["Shankar", "Pandey", 25, 5.9, True, None]
# # print(type(lst1), type(lst2))
# # print(lst1, lst2)
# print(lst1[2])
# print(lst2[3])
# print(lst2[-1])


# List index : Each item/element in a list has its own unique index. This index can be used to access any particular item from the list. the first item has index[0].
 
# colors =["red", 1, "Yellow"]
#            [0] [1] [2]
                # [-3] [-2][-1]

# Accessing list items: We can access list items by using its index with the square bracket syntax[]. 
# Negative indexing is also used to access items but from the end of the list..

# colors = ["Red", "Green", "Blue", "Yellow", "Green"]
# if "Yellow" in colors:
#     print("Yellow is present.")
# else:
#     print("Yellow is absent.")


# colors = ["Red", "Green", "Blue", "Yellow", "Green"]
# if "Orange" in colors:
#     print("Orange is present.")
# else:
#     print("Orange is absent.")

# Range of index: Can print a range of list by specifying where you want to start, where you want to end and if you want to skip elements in between the range.
# Syntax: listName[start:end:jumpIndex]

# animals = ["cat", "dog", "bat", "mouse", "pig", "horse", "donkey", "goat", "cow"]
# print(animals[3:7])	#using positive indexes
# print(animals[-7:-2])	#using negative indexes'
# print(animals[-7:-2:1])	#using negative indexes'
# print(animals[1:8:3])


# list methods:
# list.sort() method sort the list in ascending order. The original list is updated.

# listColor = ["Red","Green","Yellow"]
# print(listColor)
# listColor.sort()
# print(listColor)

# # numlist1 = [1,2,3,4,5,6,7,"8"]
# # numlist1.sort()
# # print(numlist1)
# numlist2 = [1,2,3,4,5,6,7]
# numlist2.sort()
# print(numlist2)

# if we want to print the list in descending order we have to give reverese=True as paramenter in sort method.
# listColor = ["Red","Green","Yellow"]
# print(listColor)
# listColor.sort(reverse=True)
# print(listColor)

# # numlist1 = [1,2,3,4,5,6,7,"8"]
# # numlist1.sort() error not supported between instances of str and int
# # print(numlist1)
# numlist2 = [1,2,3,4,5,6,7]
# numlist2.sort(reverse=True)
# print(numlist2)

# reverse()
# This method reverses the order of the list.

# Example:
# colors = ["voilet", "indigo", "blue", "green"]
# colors.reverse()
# print(colors)

# num = [4,2,5,3,6,1,2,1,2,8,9,7]
# num.reverse()
# print(num)

# index() method returns the index of the first occurence of the list item.

# colors=["voilet", "green", "indig", "blue", "green"]
# print(colors.index("green"))
# num = [4,2,5,3,6,1,2,1,3,2,8,9,7]
# print(num.index(3))


# count returns the count of the number of items with the given value.
# colors = ["violet", "green", "indigo", "blue", "green"]
# print(colors.count("green"))



# num = [4,2,5,3,6,1,2,1,3,2,8,9,7]
# num.count(3)

# copy returns a copy of the list.This can be done to perform operations on the list without modifying the original list.


# colors = ["voilet", "green", "indigo", "blue"]
# newlist = colors.copy()
# print(colors)
# print(newlist)


# append method appends items to the end of the existin list.
# colors = ["voilet", "indigo", "blue"]
# colors.append("green")
# print(colors)

# insert method inserts an item at given index.User has to specify index and the item to be inserted within the insert method.

# colors =["voilet", "indigo", "blue"]
# print(colors)
# colors.insert(1, "green")
# print(colors)


# extend() method adds an entire list or any other collection datatype(set, tuple, dictionary) to the existing list.
#add a list to a list
# colors = ["voilet", "indigo", "blue"]
# rainbow = ["green", "yellow", "orange", "red"]
# colors.extend(rainbow)
# print(colors)


# concatenating  two lists can simply concatenate two list to join two list.
# colors = ["voilet", "indigo", "blue", "green"]
# colors2 = ["yellow", "orange", "red"]
# print(colors + colors2)



# tuples are ordered collection of data items. They store multiple items in a single variable.Tuple items are separated by commas and enclosed by round brackets(). Tuples are unchangeable meaning we can not alter them after creation
# tuple1 = (1,2,2,3,5,4,6)
# tuple2 = ("Red", "Green", "Blue")
# print(tuple1)
# print(tuple2)
# print(tuple1.length()) tuple object has no attribute length error


# Tuple indexes :Each item/element in a tuple has its own unique index. This index can be used to access any particular item from the tuple. The first item has index [0], 

# country =("Spain", "Nepal", "Germany", "Australia")
# print(country[0])
# print(country[1])
# print(country[-1])
# print(country[3])


# def isPresent():
#     if "Germany" in country:
#         print("It is there")
#     else:
#         print("Not here")
# isPresent()

# Range of Index: We can print range of tuple items by specifying where do you want to start, where do you want to end. If you want to skip elements in between the range.
# Syntax Tuple[start:end:jumpIndex]
# animals = ("cat", "dog", "bat", "mouse", "pig", "horse", "donkey", "goat", "cow")
# print(animals[3:7])     #using positive indexes
# print(animals[-7:-2])   #using negative indexes
# print(animals[-7:-2:2])   #using negative indexes

# animals = ("cat", "dog", "bat", "mouse", "pig", "horse", "donkey", "goat", "cow")
# print(animals[:6])      #using positive indexes
# print(animals[:-3])     #using negative indexes

# When no start index is provided, interpreter prints all the values from start up to the end index provided.

# animals = ("cat", "dog", "bat", "mouse", "pig", "horse", "donkey", "goat", "cow") printing every 3rd consecutive withing given range
# print(animals[1:8:3])


# Manipulating Tuples : Tuples are immutable, hence if we want to remove or change tuuple items, the first we have to convert it back to tuple.


# countries = ("Spain", "Italy", "India", "England", "Germany")
# temp = list(countries)
# temp.append("Russia")       #add item 
# temp.pop(3)                 #remove item
# temp[2] = "Finland"         #change item
# countries = tuple(temp)
# print(countries)

# Thus, we convert the tuple to a list, manipulate items of the list using list methods, then convert list back to a tuple.

# However, we can directly concatenate two tuples without converting them to list.

# Example:
# countries = ("Pakistan", "Afghanistan", "Bangladesh", "ShriLanka")
# countries2 = ("Vietnam", "India", "China")
# southEastAsia = countries + countries2
# print(southEastAsia)


# tuple methods: As tuple is immutable so there are limited built in methods. 
# count() method of tuple returns thenumber of times the given element appears in tupple.
# Tuple1 = (0, 1, 2, 3, 2,"go", 3, 1, 3, 2)
# res = Tuple1.count(3)
# print('Count of 3 in Tuple1 is:', res)



# index()method returns the first occurence of the given element from the tuple.

# Tuple = (0, 1, 2, 3, 2, 3, 1, 3, 2)
# res = Tuple.index(3)
# print('First occurrence of 3 is', res)


# String formatting in python
# String formatting can be done in python using format method

# letter = "Hey my name is {1} and I am from {0}"
# country = "India"
# name = "Harry"
# print(letter.format(country,name))
# print(f"Hey my name is {name} and I am from {country}")
# print(f"We use f-strings like this: Hey my name is {{name}} and I am from {{country}}")

# txt= "For only {price: 2f} dollars!"
# print(txt.format(price=49))

# price = 49.09999
# txt = f"For only {price:.2f} dollars!"
# print(txt)
# # print(txt.format())
# print(f"{2 * 30}"))

# f-strings in python is a new string formatting mechanism introduced by the PEP 498. It is also known as Literal String Interpolation or more commonly as F-strings(fcharacter preeceding the string literal). The primary focus of this mechanism is to make the interpolation easier.When we prefix the string with the letter "f", the string becomes the f-string itself. The f-string can be formatted in much same as the str.format() method. The f-string offers a convenient way to embed Python expression inside string literals for formatting.format


# Docstrings in python

# Python docstrings are the string literals that appear right after the definition of a function, method, class, or module.


# def square(n):
#     '' 'Take in a number n, returns the square of n '''
#     print(n**2)



# square(5) 


# def add(num1, num2):
#     """
#     Add up two integer numbers.

#     This function simply wraps the ``+`` operator, and does not
#     do anything interesting, except for illustrating what
#     the docstring of a very simple function looks like.

#     Parameters
#     ----------
#     num1 : int
#         First number to add.
#     num2 : int
#         Second number to add.

#     Returns
#     -------
#     int
#         The sum of ``num1`` and ``num2``.

#     See Also
#     --------
#     subtract : Subtract one integer from another.

#     Examples
#     --------
#     >>> add(2, 2)
#     4
#     >>> add(25, 0)
#     25
#     # >>> add(10, -10)
#     0
#     """
#     return num1 + num2
# print(add(2,2))

# Python Comments vs Docstrings

# Python Comments- comments are descriptions that help programmers better understand the intent nd the functionality of the program. They are completely ignored by the Python Interpreter.

# Python docstrings-- As mentioned above, Pythons docstrings are strings used right after the definition of a function,method,class or module.They are sused to document our code.

# We can access these doctstrings using the doc attirbute.


# Python doc attribute:
# Whenever string literals are present just after the definition of a function,module,class or method,they are associated with the object as their doc attribute. We can later use this attribute to retrieve this docstring.

# def square(n):
#     ''' Takes in a number n, returns the square of n '''
#     return n**2
# print(square.__doc__  )




# Recursion in python
# Recursion is the process of definig something in terms of itself.
# Python Recursive Function:
# In python, we know that a function can call other functions. It is even possible for the function to call itself.iterThese type of construct are termed as recursive funtions.

# def factorial(num): 
#     if (num == 1 or num == 0):
#         return 1
#     else:
#         return (num * factorial(num - 1)) 
  
# # Driver Code 
# num = 7; 
# print("Number: ",num)
# print("Factorial: ",factorial(num))

# def fibonacci(n: int) -> list[int]:
#     """Return a list containing the first n numbers of the Fibonacci sequence."""
#     if n <= 0:
#         return []
#     if n == 1:
#         return [0]

#     sequence = [0, 1]
#     while len(sequence) < n:
#         next_value = sequence[-1] + sequence[-2]
#         sequence.append(next_value)

#     return sequence


# print(fibonacci(8))
# # Output: [0, 1, 1, 2, 3, 5, 8, 13]


# Python Sets are unordered collection of data items. They store multiple items in a single variable. Sets items are seperated by commas and enclosed within curly brackets{}. Sets are unchangeable, meaning you can not change items or the sets once created. Sets do not contain duplicate items.

# info = {"Carla", 19, False, 5.9, 19}
# print(info)

# Here we see that the items of set occur in random order and hence they can not be accessed using index numbers. Also sets do not allow duplicate values.


# info ={}
# print(type(info)), Python creates an empty dictionary (dict), not a set, because curly braces {} are shared by both dictionaries and non-empty sets

# empty_set = set()to create empty set
# print(type(empty_set))
# Accessing set items:

# Using a for loop
# You can access items of set using a for loop
# info = {"Carla", 19, False, 5.9}
# for item in info:
#     print(item)



# Joining of Sets: Sets in python more or less work in the same way as sets in mathematics. We can perform operations like union and intersection on the sets just like in mathematics.


# 1. Union() and update():
# The union() and update() methods prints all items that are present in the two sets. The union() methods returns a new set whereas update() method adds items into the existing set from another set.


# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities3 = cities.union(cities2)
# print(cities3)


# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities.update(cities2)
# print(cities)

# intersection and intersection update ()

# the intersection () and intersection_update () methods prints only items that are similar to both the sets. The intersection method returns a new set whereas intersection_update() method updates into the existing set from another set.


# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities3 = cities.intersection(cities2)
# print(cities3)


# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities.intersection_update(cities2)
# print(cities)

# symmetric_difference and symmetric_difference_update(): prints only items that are not similar to both the sets. The symmetric_update() methods prints only items that are not similar to both the sets. The symmetric_difference() method returns a new set whereas symmtric difference_update() method updates into the existing set from another set.


# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities3 = cities.symmetric_difference(cities2)
# print(cities3)


# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities.symmetric_difference_update(cities2)
# print(cities)



# difference() and difference_update():The difference() and difference_update() methods prints only items that are only present in the original set and not in both the sets. The difference() method returns a new set whereas difference_update() method updates into the existing set from another set.

# Example:
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Seoul", "Kabul", "Delhi"}
# cities3 = cities.difference(cities2)
# print(cities3)


# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Seoul", "Kabul", "Delhi"}
# print(cities.difference(cities2))


# set methods
#  isdisjoint() method checks if items of given set are present in another set. This method returns False if items are present, else it returns True.


# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# print(cities.isdisjoint(cities2))

# issuperset():
# The issuperset() method checks if all the items of a particular set are present in the original set. It returns True if all the items are present, else it returns False.
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Seoul", "Kabul"}
# print(cities.issuperset(cities2))
# cities3 = {"Seoul", "Madrid","Kabul"}
# print(cities.issuperset(cities3))


# The issubset() method checks if all the items of the original set are present in the particular set. It returns True if all the items are present, else it returns False.


# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Delhi", "Madrid"}
# print(cities2.issubset(cities))


# add() if you want to add a single item to the set use the add() method.

# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities.add("Helsinki")
# print(cities)


# update() if you want to add more than one item simply create another set or any other iterable object(list tuple dictionary) and use the update() method to add it into the existing set.
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Helsinki", "Warsaw", "Seoul"}
# cities.update(cities2)
# print(cities)


# remove()/discard() to remove items fromthe list.

# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities.remove("Tokyo")
# print(cities)

# The main difference between remove and discard is that, if we try to delete an item which is not present in set, then remove() raises an error whereas discard() does not raise any error.
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities.remove("Seoul")
# print(cities)

# Output:
# KeyError: 'Seoul'


# pop() method removes the last item of the set but the catch is that we dont know which items gets popped as sets are unordered. However you can access the popped item if you assign the pop() method to a variable.
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# item = cities.pop()
# print(cities)
# print(item)


# del is not a method, rather it is a keyword which deletes the set entirely
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# del cities
# print(cities)

# Output:
# NameError: name 'cities' is not defined We get an error because our entire set has been deleted and there is no variable called cities which contains a set.

# What if we don’t want to delete the entire set, we just want to delete all items within that set?


# clear(): this method clears all items in the set and prints an empty set.

# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities.clear()
# print(cities)


# check if item exists
# # You can also check if an item exists in the set or not.
# info = {"Carla", 19, False, 5.9}
# if "Carla" in info:
#     print("Carla is present.")
# else:
#     print("Carla is absent.")


# Python Dictionaries: are ordered collection of data items .They store multiple items in single variable. Dictionary items are key-value pairs that are separated by commas and enclosed within curly brackets{}.
# info = {'name':'Karan', 'age':19, 'eligible':True}
# print(info)



# Accessing Dictionary items 
# 1. Accessing single values: Values in dictionary can be accessed using keys. We can accesss dictionary values by mentioning keys either in square brackets or by using get method.
# info = {'name':'Karan', 'age':19, 'eligible':True}
# print(info['name'])
# print(info.get('eligible'))



# Accessing multiple values:
# We can print all the values int the dictionary using values method.

# info = {'name':'Karan', 'age':19, 'eligible':True}
# print(info.values())

#Accessing Keys:
# We can print all the keys in the dictionary using keys() method.

# info = {'name':'Karan', 'age':19, 'eligible':True}
# print(info.keys())


# Accessing key-value pairs
# All key value pairs in the dictionary using items() method.

# info = {'name':'Karan', 'age':19, 'eligible':True}
# print(info.items())


# Dictionary methods: Dictionary uses several methods for manipulation. 

# # update() this method updates the value of key provided to it if the item already exists in the dictionary, else it creates a new key-value pair

# info = {'name':'Karan', 'age':19, 'eligible':True}
# print(info)
# info.update({'age':20})
# info.update({'DOB':2001})
# print(info)


# Removing items from dictionary :
#  clear() method removes all the items from the list.
# info = {'name':'Karan', 'age':19, 'eligible':True}
# info.clear()
# print(info)


# pop() method removes the key value pair whose key is passed as parameter

# info = {'name':'Karan', 'age':19, 'eligible':True}
# info.pop('eligible')
# print(info)

# popitem() method removes the last key-value pair from dictionary
# info = {'name':'Karan', 'age':19, 'eligible':True, 'DOB':2003}
# info.popitem()
# print(info)


# del() to remove a dictionary items

# info = {'name':'Karan', 'age':19, 'eligible':True, 'DOB':2003}
# del info['age']
# print(info)


# If key is not provided, then the del keyword will delete the dictionary entirely.

# Example:
# info = {'name':'Karan', 'age':19, 'eligible':True, 'DOB':2003}
# del info
# print(info)
# Output:
# NameError: name 'info' is not defined




# Python - else in Loop -- As you have learned before the else clause is used along with the if statement.

# Python allows the else keyword to used with the for and while loops too. The else block appears after the body of the loop. The statements in the else block will be executed after all iterations are completed.The program exits the loops only the else block is executed.

# Syntax  
# for counter in sequence: 
    #statements inside the for loop
# else: 
    #statements inside the else block


# for x in range(5):
#     print ("iteration no {} in for loop".format(x+1))
# else:
#     print ("else block in loop")
# print ("Out of loop")

# for i in range(5):
#     print(i)
#     if i==4:
#      break
# else:
#     print("sorry no i")

# for i in []:
#     print(i)
#     if i==4:
#      break
# else:
#     print("sorry no i")

# i = 0
# while i<7:
#   print(i)
#   i = i + 1
#   if i == 4:
#     break
  
# else:
#     print("Sorry no i")



# Exception Handling is the process of responding to the unwanted or unexpected events when a computer program runs. Exception. handling deals with these events to avoid the program or system crashing, and without this process,exxceptions would disrupt the normal operation of program.
# python has many buit-in exceptions that are raised when your program encounters an error(something in the program goes wrong).
# When these exceptions occur, the Python interpreter stops the current proccess and passes it to the calling process until it is handled, the program will crash.

# try .....except blocks are used in python to handle errors and exceptions.The code in try block runs when there is no error. If the try block catches errro, then the except block is executed.ExceptionGroup
# Syntax:
# try:
#      #statements which could generate 
#      #exception
# except:
#      #Soloution of generated exception

# try:
#     num = int(input("Enter an integer: "))
# except ValueError:
#     print("Number entered is not an integer.")


# # finally Clause: finally code block is also a part of exception handling. When we handle exception using try and except block, we can include finally block at the end. The finally block is always executed, so it is generally used for doing the concluding tasks like closing file resources or closing database connection or may ne ending the program execution with a delightful message.
# Syntax:
#     try:
#    #statements which could generate 
#    #exception
# except:
#    #solution of generated exception
# finally:
#     #block of code which is going to 
#     #execute in any situation
    
# The finally block is executed irrespective of the outcome of try ....except ....else blocks. One of the important use cases of finally block is in the function which returns a value.
# try:
#     num = int(input("Enter an integer: "))
# except ValueError:
#     print("Number entered is not an integer.")
# else:
#     print("Integer Accepted.")
# finally:
#     print("This block is always executed.")

# def func1():
#   try:
#     l = [1, 5, 6, 7]
#     i = int(input("Enter the index: "))
#     print(l[i])
#     return 1
#   except:
#     print("Some error occurred")
#     return 0

# #   finally:
#     # print("I am always executed")
#     print("I am always executed")


# x = func1()
# print(x)

# In python, we can raise custom errors by using the raise keyword.
# Syntax 
# class CustomError(Exception):
#   # code ...
#   pass

# try:
#   # code ...

# except CustomError:
#   # code...

# salary = int(input("Enter salary amount:"))
# if not 2000<salary<5000:
#     raise valueError("Not a valid sorry")


# If ... Else in One Line
# There is also a shorthand syntax for the if-else statement that can be used when the condition being tested is simple and the code blocks to be executed are short. Here's an example:

# a = 2
# b = 330
# print("A") if a > b else print("B")
# You can also have multiple else statements on the same line:

# Example
# One line if else statement, with 3 conditions:

# a = 330
# b = 330
# print("A") if a > b else print("=") if a == b else print("B")
# Another Example
# result = value_if_true if condition else value_if_false
# This syntax is equivalent to the following if-else statement:

# if condition:
#     result = value_if_true
# else:
#     result = value_if_false
# Conclusion
# The shorthand syntax can be a convenient way to write simple if-else statements, especially when you want to assign a value to a variable based on a condition.
# However, it's not suitable for more complex situations where you need to execute multiple statements or perform more complex logic. In those cases, it's best to use the full if-else syntax.


# a = 330000
# b = 3303
# print("A") if a > b else print("=") if a == b else print("B")


# c = 9 if a>b else 0
# print(c)

# Enumerate Function type in Python  is built-in function which allows to loop over a sequence such as list tuple,string and get the index and value of each element in the sequence at the same time.

# Loop over a list and print the index and value of each element
# fruits = ['apple', 'banana', 'mango']
# for index, fruit in enumerate(fruits):
#     print(index, fruit)

# The enumerate function returns a tuple containing the index and the value of each element in the sequence. use for loop to unpack these tuples and assign them to variables.vars

# Changing the start index - By default the enumerate function starts the index at 0, but you can specify a different starting index by passing it as an argument to the enumerate function.
# Loop over a list and print the index (starting at 1) and value of each element
# fruits = ['apple', 'banana', 'mango']
# for index, fruit in enumerate(fruits, start=1):
#     print(index, fruit)

# The enumerate function is often used when you need to loop over a sequence and perform some action with both index and value of each element. For example we use it to loop over a list to strings and print the index and value of each string in a formatted way.
# fruits = ['apple', 'banana', 'mango']
# for index, fruit in enumerate(fruits):
#     print(f'{index+1}: {fruit}')
# In addition to lists, you can use the enumerate function with any other sequence type in Python, such as tuples and strings. Here's an example with a tuple:

# Loop over a tuple and print the index and value of each element
# colors = ('red', 'green', 'blue')
# for index, color in enumerate(colors):
#     print(index, color)
# # And here's an example with a string:

# # Loop over a string and print the index and value of each character
# s = 'hello'
# for index, c in enumerate(s):
#     print(index, c)

#     marks = [12, 56, 32, 98, 12,  45, 1, 4]

# # index = 0
# # for mark in marks:
# #   print(mark)
# #   if(index == 3):
# #     print("Harry, awesome!")
# #   index +=1

# for index, mark in enumerate(marks, start=1):
#   print(mark)
#   if(index == 3):
#     print("Harry, awesome!")


# Importing python is the process of loading code from a Python module into the current script. This allows you to use the functions and variables defined in the module in your current script, as well as any additional modules that the imported module may depend on.
# To import a module in Python, we use the import statment followed by the name of the module. For example, to import the math module, which contains a variety of mathematical functions

# import math
# result= math.sqrt(9)
# print(result)

# # can also import specific functions or variables from a module using the from keyboard. 
# from math import sqrt,pi
# result = sqrt(9)
# print(result)
# print(pi)


# You can also import specific functions or variables from a module using the from keyword. For example, to import only the sqrt function from the math module, you would write:

# from math import sqrt

# result = sqrt(9)
# print(result)  # Output: 3.0
# # You can also import multiple functions or variables at once by separating them with a comma:

# from math import sqrt, pi

# result = sqrt(9)
# print(result)  # Output: 3.0

# print(pi)  # Output: 3.141592653589793
# importing everything
# It's also possible to import all functions and variables from a module using the * wildcard. However, this is generally not recommended as it can lead to confusion and make it harder to understand where specific functions and variables are coming from.

# from math import *

# result = sqrt(9)
# print(result)  # Output: 3.0

# print(pi)  # Output: 3.141592653589793
# Python also allows you to rename imported modules using the as keyword. This can be useful if you want to use a shorter or more descriptive name for a module, or if you want to avoid naming conflicts with other modules or variables in your code.

# The "as" keyword
# import math as m

# result = m.sqrt(9)
# print(result)  # Output: 3.0

# print(m.pi)  # Output: 3.141592653589793
# # The dir function
# # Finally, Python has a built-in function called dir that you can use to view the names of all the functions and variables defined in a module. This can be helpful for exploring and understanding the contents of a new module.
# # 
# import math

# print(dir(math))
# This will output a list of all the names defined in the math module, including functions like sqrt and pi, as well as other variables and constants.

# In summary, the import/ statement in Python allows you to access the functions and variables defined in a module from within your current script. You can import the entire module, specific functions or variables, or use the * wildcard to import everything. You can also use the as keyword to rename a module, and the dir function to view the contents of a module.


#  if __name__ == "__main__":
# #     main()
# # if "__name__ == "__main__" in Python
# # The if __name__ == "__main__" idiom is a common pattern used in Python scripts to determine whether the script is being run directly or being imported as a module into another script.

# # In Python, the __name__ variable is a built-in variable that is automatically set to the name of the current module. When a Python script is run directly, the __name__ variable is set to the string __main__ When the script is imported as a module into another script, the __name__ variable is set to the name of the module.

# def main():
#     # Code to be run when the script is run directly
#     print("Running script directly")

# if __name__ == "__main__":
#     main()

# In this example, the main functions contains the code that should be run when the script is run directly. The if statement at the bottom checks whether the __name__ varible is equal to __main__. If it is, the main function called.


# This idiom is useful because it allows you to reuse code from a script by importing it as a module into another script,without running the code in the original script. For exxample,consider the following script.

# def main():
#      print("Running script directly")
# if __name__ == "__main__":
#      main()

# If you run this script directly, it will output "Running script directly". However, if you import it as a module into another sript and call the main function from the imported module, it will not output anything.

# import exercise
# exercise.main()


# This can be useful if you have a code that you want to reuse in multiple scripts, but you only want to run when the script is run directly and not when it's imported as a moduel 

# It's important to note that the if __name__ == "__main__" idiom is not required to run a Python script. You can still run a script without it by simply calling the functions or running the code you want to execute directly. However, the if __name__ == "__main__" idiom can be a useful tool for organizing and separating code that should be run directly from code that should be imported and used as a module.

# In summary, the if __name__ == "__main__" idiom is a common pattern used in Python scripts to determine whether the script is being run directly or being imported as a module into another script. It allows you to reuse code from a script by importing it as a module into another script, without running the code in the original script.

# The os module in Python is a built-in library that provides functions for interacting with the operating system. It allows you to perform a wide variety of tasks, such as reading and writing files, interacting with the file system, and running system commands.

# Here are some common tasks you can perform with the os module:

# Reading and writing files The os module provides functions for opening, reading, and writing files. For example, to open a file for reading, you can use the open function:

# import os
# # open the file in read only mode

# f= os.open("myfile.txt", os.O_RDONLY)

# #Read the contents of the file

# contents = os.read(f,1024)

# # print("File opened and read")

# # close the file

# os.close(f)



# Before we dive into the differences between local and global variables, let's first recall what a variable is in Python.

# A variable is a named location in memory that stores a value. In Python, we can assign values to variables using the assignment operator =. For example:

# x= 5
# y ="Hello world"

# Local variable is a variable that is defined within a function and is only accessible within that function. It is created when the function is called and is destroyed when the function returns.

# On the other hand, a global varibale is a variable that is defined outside of a function and is accesssible from within any function in your code.

# x= 10 # global variable

# def my_function():
#     y=5 #local variable
#     print(y)
# my_function()
# print(x)
# print(y) #this will cause an error because y is a local variable and is not accessible outside of the function


# The global keyword is used to declare that a variable is a global variable and should be assessed from the global scope. 

# def my_function():
#     global x
#     x=5
#     y=5

# my_function()
# print(x)
# print(y) #this will cause an error because y is a local variable and is not accessible outside of the function

# Python provides several ways to manipulate files.

# Python provides the open() function to open a file, it takes two arguments: the name of the file and the mode in which the file should be opened. The mode can be "r" for reading , "w" for writing, or "a" for appending.

# f = open("myfile.txt", "r")

# By default the open() function returns a file object that can be used to read from or write to the file, depending on the mode

# Modes in file:
# 1. read(r): this mode opens the file for reading only and gives an error if the file does not exist. This is the default mode if no mode is passed as parameter.
# 2. write(w): this mode opens the file for writing only and creates a new file if the file does not exist.
# 3. append(a): This mode opens the file for appending only and creates a new file if the file does not exist.
# 4. create(x): This mode creates a flle and gives an error if the file already exists.
# 5.  text(t): Apart from these modes we also need to specify how the file must be handled. t mode is used to handle text files. t refers to the text mode . There is no difference between r and rt or w and wt since the tet mode is the default.The default mode is "r"
# 6. binary(b): used to handle binary files (images, pdfs etc)

# Reading from a file:

# f = open('myfile.txt', "r")
# contents = f.read()
# print(contents)


# writing to a file:
# To write a file, we first need to open it in write mode

# f = open('myfile.txt', "w")

# # We can use the write() method to write to the file.
# f.write("Hellow World")
# Keep in mind that writing to a file will overwrite its content. If you want to append to a file instead of overwriting it , you can open it in append mode.

# f = open('myfile.txt', "a")
# f.write("Will be a doctorate Shankar PAnde")


# Closing a File
# It is important to close a file after you are done with it. This releases the resources used by the file and allows other programs to access it.

# To close a file, you can use the close() method.

# f = open('myfile.txt', 'r')
# # ... do something with the file
# f.close()
# The 'with' statement
# Alternatively, you can use the with statement to automatically close the file after you are done with it.

# with open('myfile.txt', 'r') as f:
#     # ... do something with the file


# the readline() method reads a single line from the file. If we want to read multiple lines we can use a loop.
# f = open('myfile.txt', 'r')
# while True:
#     line = f.readline()
#     if not line: 
#         break
#     print(line)
#  This method reads all the lines of the file and return them as list of strings.

# writelines() method: it writes a sequence of strings to a file.the sequence can be any iterable onject, such as list or tuple

# f = open('myfile.txt', 'w')
# lines = ['line 1\n', 'line 2\n', 'line 3\n']
# f.writelines(lines)
# f.close()

# This will write the strings in the lines list to the file myfile.txt. The \n characters are used to add new line characters to the end of each string.

# It does not add newline characters between the strings in sequence.If you want to add new lines between strings you can use a loop to write each string separately.

# f = open ('myfile.txt', "w")
# lines = ['line 1', 'line 2', 'line 3']
# for line in lines:
#     f.write(line + '\n')
# f.close()


# seek() and tell() function are used to work with file objects and their positions within a file. These functions are part of the built-in io module, which provides a oonsistent interface for reading and writing to various file-like objects, such as files, pipes and in-memory buffers.

# seek() function allows you to move the current position within a file to a specific point. The position is specified in bytes, and you can move either forward or backward from the current position. For example
# with open ('myfile.txt', "r") as f:
#     f.seek(10)
#     data = f.read(5)
#     print(data)

# The tell() function returns the current position within the file, in bytes. This can be useful for keeping track of your location within the file or for seeking to a specific position relative to the current position. For example:

# with open('myfile.txt', 'r') as f:
#     data =f.read(10)
#     # save the current position
#     current_position = f.tell()
#     # seek to the saved position
#     f.seek(current_position)

#     print(data)

# truncate function -When you open a file in Python using the open function, you can specify the mode in which you want to open the file. If you specify the mode as 'w' or 'a', the file is opened in write mode and you can write to the file. However, if you want to truncate the file to a specific size, you can use the truncate function.

# with open('myfile1.txt', 'w') as f:
#     f.write("Hello World!")
#     f.truncate(5)
# with open('myfile1.txt', 'r') as f:
#     print(f.read())


# Lamda Functions in Python: is a small anonymous function without a name. It is defined using lamda keyword and has the following syntax:
# lambda arguments: expression

# The are often used in situations where a small function is required for a short period of time. They are commonly used as arguments to higher order functions, such as map, filter, and reduce.

# Function to double the input
# def double(x):
#     return x*2
# # Lambda funciton to double the input
# lambda x: x*2

# The above lambda function has the same functionality as the double function defined earlier. However, the lambda function is anonymous, as it does not have a name.

# Lambda functions can have multiple arguments, just like regular functions. Here is an example of a lambda function with multiple arguments:



# Function to calculate the product of two numbers

# def multiply (x, y):
#     return x*y

# # lambda function to calculate the product of two numbers
# lambda x,y:x*y


# Lambda functions can also include multiple statements, but they are limited to a single expression. For example:

# # Lambda function to calculate the product of two numbers,
# # with additional print statement
# lambda x, y: print(f'{x} * {y} = {x * y}')
# In the above example, the lambda function includes a print statement, but it is still limited to a single expression.

# Lambda functions are often used in conjunction with higher-order functions, such as map, filter, and reduce which we will look into later.

# def appl(fx, value):
#   return 6 + fx(value)

# double = lambda x: x * 2
# cube = lambda x: x * x * x
# avg = lambda x, y, z: (x + y + z) / 3

# print(double(5))
# print(cube(5))
# print(avg(3, 5, 10))
# print(appl(lambda x: x * x , 2))



# In Python, the map, filter, and reduce functions are built-in functions that allow you to apply a function to a sequence of elements and return a new sequence. These functions are known as higher-order functions, as they take other functions as arguments.

# map-The map function applies a function to each element in a sequence and returns a new sequence containing the transformed elements. The map function has the following syntax:
# map(function, iterable)
# The function argument is a function that is applied to each element in the iterable argument. The iterable argument can be a list, tuple, or any other iterable object.

# List of numbers
# numbers= [1,2,3,4,5]

# # Double each number using the map fucntion
# doubled = map(lambda x:x*2, numbers)
# # print the double numbers

# print(list(doubled))


# In the above example, the lambda function lambda x :x*2 is used to double each element in the numbers list. The main function applies the lambda function to each element in the list and returns a new list containing the doubled numbers.

# filter: function filters a sequence of elements based on a given predicate and returns a new sequence containing only the elements that meets the predicate. The filter function has the following syntax

# filter(predicate, iterable)

# The predicate argument is  a function that returns a boolean value and is applied to each element in the iterable argument. The iterable argument can be a list, tuple, or any other iterable object.


# list of numbers 
# numbers= [1,2,3,4,5]

# # get only the even numbers using the filter function

# evens = filter(lambda x: x%2==0, numbers)

# print(list(evens))


# In the above example the lambda function lamda x: x%2==0 is used to filter the even numbers from the numbers list. The filter function applies the lambda function to each element in the list and returns a new list containing only the even numbers.


# reduce function is higher order function that applies a funciton to a sequence and returns a single value. It is a part of the function modules in Pythonn and has the following syntax.

# reduce(function, iterable)

# The function argument is a funciton that takes in two arguments and returns a single value. The iterable argument is a sequence of elements, such as list tuple.

# # The reduce funciton applies the function of the first two elements in the iterable and then applies the function to the result and the next element and so on. The reduce function returns the final result.
# from functools import reduce

# # List of numbers
# numbers = [1, 2, 3, 4, 5]

# # Calculate the sum of the numbers using the reduce function
# sum = reduce(lambda x, y: x + y, numbers)

# # Print the sum
# print(sum)


# In the above example, the reduce function applies the lambda function lambda x, y: x + y to the elements in the numbers list. The lambda function adds the two arguments x and y and returns the result. The reduce function applies the lambda function to the first two elements in the list (1 and 2), then applies the function to the result (3) and the next element (3), and so on. The final result is the sum of all the elements in the list, which is 15.

# It is important to note that the reduce function requires the functools module to be imported in order to use it.


# 'is' vs '==' in Python
# In Python, is and == are both comparison operators that can be used to check if two values are equal. However, there are some important differences between the two that you should be aware of.

# The is operator compares the identity of two objects, while the == operator compares the values of the objects. This means that is will only return True if the objects being compared are the exact same object in memory, while == will return True if the objects have the same value.

# a=[1,2,3]
# b=[1,2,3]

# print(a==b) #true
# print(a is b) #false


# In this case, a and b are two separate lists that have the same values, so == returns True. However, a and b are not the same object in memory, so is returns False.

# One important thing to note is that, in Python, strings and integers are immutable, which means that once they are created, their value cannot be changed. This means that, for strings and integers, is and == will always return the same result:

# a = "hello"
# b = "hello"

# print(a == b)  # True
# print(a is b)  # True

# a = 5
# b = 5

# print(a == b)  # True
# print(a is b)  # True
# # In these cases, a and b are both pointing to the same object in memory, so is and == both return True.


# For mutable objects such as lists and dictionaries, is and == can behave differently. In general, you should use == when you want to compare the values of two objects, and use is when you want to check if two objects are the same object in memory.

# I hope this helps clarify the difference between is and == in Python!



# Object Oriented Programming (OOP) is a programming paradigm that is based on the concept of objects, which can contain data and code that manipulates that data. In Python, OOP is implemented using classes and objects.

# 1 PRocedural Programming
# 2. Object-Oriented Programming


# The procedure we are following till now is the Procedural Programming approach. So, in this session, we will learn about the Object Oriented Programming approach. So in this session we will learn about object oriented programming. The basic idea of object oriented programming in Python is to use classess and objects to represet the real world concepts and entities.

# A class is a blueprint or template for creating objects. It defines the properties and methods that an object of that class will have. Properties are the data or state of an object and methods are the actions or behaviors that an object can perform.PermissionError

# An object is an instance of a class and it contains its own data and methods. For example , you could create a class called "Person" that has properties such as name and age, and methods such as speak() and walk(). Each instance of the Person class would be a unique object with its own name and age, but they would all have the same methods to speak and walk.

# One of the key features of OOP in Python is encapsulation, which means that the internal state of an object is hidden and can only be accessed or modified through the object's methods. This helps to protect the object's data and prevent it from being modified in unexpected ways.

# Another key feature of OOP in Python is inheritance, which allows new classes to be created that inherit the properties and methods of an existing class. This allows for code reuse and makes it easy to create new classes that have similar functionality to existing classes.

# Polymorphism is also supported in Python, which means that objects of different classes can be treated as if they were objects of a common class. This allows for greater flexibility in code and makes it easier to write code that can work with multiple types of objects.

# In summary, OOP in Python allows developers to model real-world concepts and entities using classes and objects, encapsulate data, reuse code through inheritance, and write more flexible code through polymorphism.


# def hello():
#     print("hello")
# hello()


# sales1 = 6000
# profit1 = 2000
# ad1 = 1000
# # rajeev.sales

# sales2 = 6000
# profit2 = 2000
# ad2 = 1000 
# # vikrant.sales

# sales3 = 6000
# profit3 = 2000
# ad3 = 1000


# RailwayForm   ---> Class [blueprint]
# harry --> harry ki info wala form --> Object [entity]
# tom --> tom ki info wala form --> Object [entity]
# shubham -- shubham ki info wala form --> Object [entity]
# # shubham.changeName("Shubhi")



# Python Class and Objects:

# A class is a blueprint or a template for creating objects, providing initial values for state(member variables or attributes), and implementations of behavior (member functions or methods) . The user-defined objects are created using the class keyword.

# Creating a class:
# class Details: 
#         name="Rohan"
#         age=20

# print(Details.name)

# # Object is the instance of the class used to access the properties of the class. Now lets create an object of the class. 

# obj1 = Details()

# print(obj1.name)

# class Person:
#   name = "Harry"
#   occupation = "Software Developer"
#   networth = 10
#   def info(self):
#     print(f"{self.name} is a {self.occupation}")


# a = Person()
# b = Person()
# c = Person()

# a.name = "Shubham"
# a.occupation = "Accountant"

# b.name = "Nitika"
# b.occupation = "HR"

# # print(a.name, a.occupation)
# a.info()
# b.info()
# c.info()


# A constructor is a special method in a class used to create and initialize an object of a class. There are different types of constructors. Constructor is invoked automatically when an object of a class is created. 

# A constructor is a unique function that gets called automatically when an object is created of a class. The main purpose of a constructor is to initialize or assign values to the data members of that class. It can not return any value other than none.


# Syntax of Python Constructor: 


# def __init__(self):
#         #initializations

# init is one of the reserved functions in python. In object oriented programming, it is known as constructor.


# 1. Parameterized Constructor in Python:
# When the constructor accepts arguments along with self, it is known as parameterized constructor. 
# These arguments can be used inside the class to assign the values to the data members.


# class Details:
#     def __init__(self, animal, group):
#         self.animal = animal
#         self.group = group

# obj1 = Details("Crab", "Crustacean")

# print(obj1.animal, "belongs to the ", obj1.group, "group.")
        


# When the constructor does not accept any arguments from the object and has only one argument, self in the constructor, it is known as Default Constructor.

# class Details: 
#     def __init__(self):
#         print("animal crab belongs to Crustaceans group")
# obj1 = Details()


# Python Decorators are a powerful and versatile tool that allow you to modify the behavior of functions and methods. They are a way to extend the functionality of a function or method without modifying its source code.

# A decorator is a function that takes another function as an argument and returns a new function that modifies the behavior of the original function. The new function is often referred to as a "decorated" function. The basic syntax for using a decorator is the following:


# @decorator_function
# def my_function():
#     pass


# The @decorator_function notation is just a shorthand for the following code:

# def my_function():
#     pass
# my_function = decorator_function(my_function)
# Decorators are often used to add functionality to functions and methods, such as logging, memoization, and access control.

# One common use of decorators is to add logging to a function.For example, you could use a decorator to log the arguments and return value of a function each time it is called.


# import logging

# def log_fucntion_call(func):
#     def decorated(*args, **kwargs):
#         logging.info(f"Calling function {func.__name__} with arguments {args} and keyword arguments {kwargs}")
#         result = func(*args, **kwargs)
#         logging.info(f"Function {func.__name__} returned {result}")
#         return result
#     return decorated

# @log_fucntion_call
# def my_fucntion(a,b):
#     return a+b
# In this example, the log_fucntion_call decorator takes a function as argument and returns a new function that logs the function call before and after the original function is called.



# Conclusion :
# Decorators are a powerful and flexible feature in Python that can be used to add functionality to functions and methods without modifying their source code. They are a great tool for separting concerns, reducing code duplication, and making your code more readable and maintainable.

# In conclusion , python decorators are a way to extend the functionality of functions and methods, by modifying its behavior without modifying the source code.They are used for a variety of purpose, such as logging, memoization, access control, and more. They are a powerful tool that can be used to make your code more readable, maintainable and extendable. 

# Getter in Python are methods that are used to access the values of an object's properties. They are used to return the value of a specific property and are typically defined using the @property decorator. 

# class MyClass:
#     def __init__(self, value):
#         self._value = value

#     @property
#     def value(self):
#         return self._value


# In this example, the MyClass has a single property, _value, which is initialized in the init method.
# The value method is defined as a getter using the @property decorator, and is used to return the value of the _value property.


# To use the getter, we can create an instance of the MyClass class, and then access the value property as if it were an attribute.
# To use the getter, we can create an instance of the MyClass class, and then access the value property as if it were an attribute.

# obj = MyClass(10)
# print(obj.value)


# Setters:  It is important to note that getters do not take any parameters and we can not set the value through getter method. For that we need setter method which can be added by decorating method with @propertyP_name.setter.

# class MyClass: 
#     def __init__(self,value):
#         self.value= value
# @property 
# def value (self):
#     return self._value

# @value.setter
# def value(self, new_value):
#     self._value = new_value


# We can use setter method like this:

# In conclusion, getters are a convenient way to access the values of object's properties, while keeping the internal representation of the property hidden. This can be useful for encapsulation and data validation.


# Inheritance in python is a mechanism that allows a class derives from another class. The child class will inherit all the public and protected propteries and methods from the parent class. In addition it can have its own properties and methods.

# class BaseClass:
#     Body of base class
# class DerivedClass (BaseClass):
#     Body of derived class


# Derived class inherits features from the base class where new features can be added to it. This results in re-usability of code.
#   1. Single Inheritance enables ad derived class to inherit properties from a single parent class, thus enabling the code reusability and the addition of new features to existing code.

# Example: 
# class Parent:
#     def func1(self):
#         print("This function is in parent class")

# class Child(Parent):
#     def func2(self):
#         print("This function is in child class")


# object = Child()
# object.func1()
# object.func2()    


# 2. Multiple Inheritance: When a class is derived from more than one base class this type of inheritance is called multiple inheritances. In multiple inheritances all the features of the base classes are inherited into the derived class. 

# Example:
# class Mother:
#     mothername = ""
#
#     def mother(self):
#         print(self.mothername)
#
# class Father:
#     fathername = ""
#     def father(self):
#         print(self.fathername)
#
#
# class Son(Mother, Father):
#     def parents(self):
#         print("father name is :", self.fathername)
#         print("Mother:", self.mothername)
#
# s1 = Son()
# s1.fathername= "Hari"
# s1.mothername= "Radha"
# s1.parents()

# # Multi level Inheritance: Features of the base class and the derived class are further inherited into the new derived class. This is similar to a relationship representing a child and a grandfather.
# class Grandfather:
#
#     def __init__(self, grandfathername):
#         self.grandfathername = grandfathername
#
#
# class Father(Grandfather):
#     def __init__(self, fathername, grandfathername):
#         self.fathername = fathername
#         Grandfather.__init__(self, grandfathername)
#
#
# class Son(Father):
#     def __init__(self, sonname, fathername, grandfathername):
#         self.sonname = sonname
#         Father.__init__(self, fathername, grandfathername)
#
#     def print_name(self):
#         print('Grandfather name :', self.grandfathername)
#         print("Father name :", self.fathername)
#         print("Son name :", self.sonname)
#
#
# s1 = Son('Prince', 'Rampal', 'Lal mani')
# print(s1.grandfathername)
# s1.print_name()


# Hierarchical Inheritance: When  more than one derived class are created from a single base this type of inheritance is called hierarchial inheritance. In this program, we have a parent (base) class and two child (derived) class.

# Example:
#
# class Parent:
#     def func1(self):
#         print("This function is in parent class.")
#
#
# class Child1(Parent):
#     def func2(self):
#         print("This function is in child 1.")
#
#
# class Child2(Parent):
#     def func3(self):
#         print("This function is in child 2.")
#
#
# object1 = Child1()
# object2 = Child2()
# object1.func1()
# object1.func2()
# object2.func1()
# object2.func3()
#


# Hybrid Inheritance consist of multiple types of inheritacne.
#
# # Example:
# class School:
#     def func1(self):
#         print("This function is in schol")
#
# class Student1(School):
#     def func2(self):
#         print("This function is in stu1de")
# class Student2(School):
#     def func3(self):
#         print("This function is in stu2de")
# class Student3(Student1, School):
#     def func4(self):
#         print("This function is in stu3de")
# object = Student3()
# object.func1()
# object.func2()


# Access specifiers or access modifiers in python programming are used to limit the access of class variables and class methods outside of class while implementing the concepts of inheritance.

# Types of access specifiers
# 1. Public access modifier
# 2. Private access modifier
# 3. Protected access modifier


# Public Access Specifier in Python: All the variables and methods(member functions) in python are by default public.
# Any instance variable in class followed by the "self" keyword ie. self.var_name are publicly accessed.
#
# class Student:
#     # constructor is defined
#     def __init__(self, age, name):
#         self.age = age
#         self.name = name
# obj = Student(21, "Harry")
# print(obj.age)
# print(obj.name)


# Private Access Modifier:  Private members of a class are those members which are only accessible inside the class. We can not use private members outside of class
# In Python, there is no strict concept of "private" access modifiers like in some other progarmming languages. However, a convention has been established to indicate that a variable or method should be considered private by prefixing its name with a double underscore (__). This is known as a "weak internal use indicator" and it is a convention only, not a strict rule. Code outside the class can still access these "private" variables and methods, but it is generally understood that they should not be accessed or modified.
#
# class Student:
#     def __init__(self, age, name):
#         self.__age = age  # An indication of private variable
#
#         def __funName(self):  # An indication of private function
#             self.y = 34
#             print(self.y)
#
#
# class Subject(Student):
#     pass
#
#
# obj = Student(21, "Harry")
# obj1 = Subject
#
# # calling by object of class Student
# print(obj.__age)
# print(obj.__funName())
#
# # calling by object  of class Subject
# print(obj1.__age)
# print(obj1.__funName())
#
#

# Private members of a class cannot be accessed or inherited outside of a class. If we try to access or to inherit the properties of private members to child class, then it will show error.


# Name mangling in Python is a technique used to protect class private and subclass-private attributes from being accidentally overwritten by subclasses. Names of class private and super private attributes are transformed by the addition of a single leading underscore and a double leading underscore respectively.
#
# class MyClass:
#     def __init__(self):
#         self.nonmangled_attribute = "I am a nonmangled attribute"
#         self.__mangled_attribute = "I am a mangled attribute"
#
# my_object = MyClass()
# print(my_object.nonmangled_attribute)
# # print(my_object.__mangled_attribute) # Throws an AttributeError
# print(my_object._MyClass__mangled_attribute)

# In the example above, the attribute_nonmangled_attribute is marked as nonmangled by convention, but still be accessed from outside the class. The attribute __mangled_attribute is private and its name is "mangled" to _MyClass__mangled_attribute, so it can not be accessed directly from outside the class but you can access it by calling _MyClass_mangled_attribute.

# Protected Access is used to describe a member that might be either a method or an attribute of a class that is intended to be accessed only by the class itself and its subclasses. In python the convention for indicating that a member is protected is to prefix its name with a single underscore(_). For example, if a class has a method called _my_method, it is indicating that the method should only be accessed by the class itself and its subclasses.
# Its important to note that the single underscore is just a naming convention, and does not actually provide any protection or restricted access to the member.
#
# class Student:
#     def __init__(self):
#         self._name ="Harry"
#     def _funcName(self):
#         return "Student"
#
# class Subject(Student):
#     pass
# obj = Student()
# obj1=Subject()
#
# # calling by object to student class
# print(obj._name)
# print(obj._funcName())
# # calling by object to subject class
# print(obj1._name)
# print(obj1._funcName())



# Static methods in Python are methods that belong to a class rather than an instance of class. They are defined using the @staticmethod decorator. and do not have access to the instance of the class. They are called on the class itself, not on an instance of the class. Static methods are often used to create utility functions that don't need to access to instance data.
#
# class Math:
#     @staticmethod
#     def add(a, b):
#         return a + b
#
# result = Math.add(1, 2)
# print(result)
#

# In this example, the add method is a static method of the Math class. It takes two parameters a and b and returns their sum. The method can be called on the class itself., without the need to create an instance of the class.

#
# class Math:
#     def __init__(self, num):
#         self.num = num
#
#     def addtonum(self, n):
#         self.num = self.num + n
#     @staticmethod
#     def add(a, b):
#         return a+b
#
# # result = Math.add(1,3)
# # print(result) # output 4
# a = Math(2)
# print(a.num)
# a.addtonum(3)
# print(a.num)
#
# print(Math.add(1, 2))


# Instance vs class variable

# Variables can be defined at class level or at the instance level.
# Class variables:are defined at the class level and are shared among all instances of the class. Theya re defined outside of any method and are usually used to store information that is common to all instances of the clas.

# class MyClass:
#     class_variable= 0
#     def __init__(self):
#         MyClass.class_variable += 1
#     def print_class_variable(self):
#         print(MyClass.class_variable)
#
# obj1 = MyClass()
# obj2 = MyClass()
# obj1.print_class_variable()
# obj2.print_class_variable()

# In the above example the class_variable is shared among all instances of the class MyClass. When we create new instances of MyClass the value of class_

# Instance variables: are defined at the instance level and are unique to each instance of the class. They are defined inside the init method and are usually to store information that is specific of each instance of the class. An instance variable can be used to store the name of an employee in a class that represents an employee.
#
# class MyClass:
#     def __init__(self, name):
#         self.name = name
#     def print_name(self):
#         print(self.name)
# obj1 = MyClass("John")
# obj2 = MyClass("Jane")
# obj1.print_name()
# obj2.print_name()

# n the example above, each instance of the class MyClass has its own value for the name variable. When we call the print_name method on obj1 and obj2, we get different values for name.

# Summary: Class variable are shared among all instances of a class and are used to store information that is common to all instances. Instance variables is crucial for writing efficient and maintainable Python.
# It's also worth noting that, in python, class variables are defined outside of any methods and don't need to be explicitly declared as class variables. They are defined in the class level and can be accessed via classname.variable_name or self.class.variable_name . But instance variables are defined inside the methods and need to be explicitly declared as instance variable using self.variable_name.

#
# class Employee:
#     def __init__(self, name):
#         self.name = name
#     def showDetails(self):
#         print(f"Then name of Employee is {self.name} ")
#
# emp1 = Employee("Shankar")
# # emp1.showDetails()
# Employee.showDetails(emp1) #gives the same output as above

#
# class Employee:
#     company_name = "Apple"
#     noofEmployees = 0
#     def __init__(self, name):
#         self.name = name
#         self.raise_amount= 0.02
#         Employee.noofEmployees += 1
#     def showDetails(self):
#         print(f"{self.name} and the raised amount in {self.noofEmployees} {self.company_name} is {self.raise_amount}   ")
# emp1 = Employee("Shankar")
#
# emp1.raise_amount = 1.05
# emp1.company_name="Shankar'S Company"
# emp1.showDetails()
# # Employee.showDetails(emp1)
#
#
# emp2 = Employee("Shankar1")
# emp2.showDetails()
# # Employee.showDetails(emp2)

# In python classes are way to define custom data types that can store data and define functions that can manipulate the data. One type of function that can be defined within a class is called a method.


# A class method is a type of method that is bound to the class and not the instance of the class.In other words, it operates on the class as a whole, rather than on a specific instance of class.Class methods are defined using the  "@classmethod" decorator, followed by a function definition. The first argument of the function is always "cls", which represents the class itself.
# Class methods are useful in several situations. For example, we might want to create a factory method that creates instances of your class in a specific way. You could define a class method that creates the instance and returns it to the caller. Another common use case is to provide alternative constructors for your class. This can be useful if you want to create instances of your class in multiple ways, but still have a consistent interface for doing so.

# To define a class method you simply use the "@classmthod" decorator before the method definition. The first argument of the method should always be "cls", which represents the class itself.

# class ExampleClass:
#     @classmethod
#     def factory_method(cls, argument1, argument2):
#         return cls(argument1, argument2)

# In this example, the "factory_method" is a class method that takes two arguments, "argument1", and "argument2".It creates a new instance of the class "ExampleClass" using the "cls" keyword, and returns the new instance to the caller.
# It's  important to note that class methods cannot modify the class in anyway. If you need to modify the class, you should use a class level variable instead.

# Conclusion: Python class methods are a powerful tool for defining functions that operate on the class as a whole, rather than on a specific instance of the class. They are useful for creating factory methods, alternative constructors and other types of methods that operate at the class level. With the knowledge of how to define and use class methods, you cna start writing more complex and organised code in Python.
#
#
# class Employee:
#     company = "apple"
#
#     def show(self):
#
#         print(f"The name is {self.name} and company is {self.company}")
#     @classmethod
#     def changeCompany(cls, newCompany):
#         cls.company = newCompany
#
#
# e1 = Employee()
# e1.name="Shankar"
# e1.show()
# e1.changeCompany("tesla")
#
# e1.show()
# print(Employee.company)
#

# In OOP, the term "constructor" refers to  a special type of method that is automatically executed when an object  is created from a class. The purpose of constructor is to initialize the object's attributes, allowing the object to be fully functional and ready to use.


# However there are times when you may want to create an object in a different way, or with different initial values, that what is provided by the default constructor. This is where class methods can be used as alternative constructors.

# A class method belongs to the class rather than to an instance of the class.One common use case for class methods as alternative constructors is when you want to create an object from data that is stored in different format such as string or dictionary. For example, consider a class named "Person" that has two attributes "name" and "age". The default constructor for the class might look like this:

# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# But if you want to create a Person object from a string that contains the person's  name and age, sepearated by comma? You can define a class method  "from_string" to do this:
#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     @classmethod
#     def from_string(cls, string):
#         name, age = string.split(",")
#         return cls(name, int(age))
#
# # Now you can create a Person object from a string like this:
#
# person = Person.from_string("Shankar, 15")
# # print(person)


# Another common use case for class methods as alternative constructors is when you wna to create an object with different set of default values than what is provided by the default constructor. For example, consider a class "Rectanlge" that has two attributes:"width" and "height". The default constructor of the class might look like this:
#
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
# # But waht if you want to create a Rectangle object with  a default width of 10 and a defeault height of 5? You can define a class method name "square" to do this:
#
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     @classmethod
#     def square(cls, size):
#         return cls(size, size)
#
#
# # Now you can create a square rectanlge like this
# rectangle = Rectangle(100, 100)


# dir() method: it returns a list of all attributes and methods available for an object. It is a useful tool for discovering what you can do with an object.
# x = [1, 2, 3]
# dir(x)
# ['__add__', '__class__', '__contains__', '__delattr__', '__delitem__', '__dir__', '__doc__', '__eq__', '__format__',
#  '__ge__', '__getattribute__', '__getitem__', '__gt__', '__hash__', '__iadd__', '__imul__', '__init__',
#  '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mul__', '__ne__', '__new__', '__reduce__',
#  '__reduce_ex__', '__repr__', '__reversed__', '__rmul__', '__setattr__', '__setitem__', '__sizeof__', '__str__',
#  '__subclasshook__', 'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse',
#  'sort']



# _dict_module: It returns a dictionary representation of an object's attributes. It is useful tool for inspection'
# class Person:
#      def __init__(self, name, age):
#          self.name = name
#          self.age = age
# p = Person("John", 30)
# p.__dict__
# print(p.__dict__)


# help() method is used to get help documentation for an object including a description of its attributes and methods.
# >> help(str)
# Help on class str in module builtins:
#
# class str(object)
#  str(object='') -> str
#  |  str(bytes_or_buffer[, encoding[, errors]]) -> str
#  |
#  |  Create a new string object from the given object. If encoding or
#  |  errors is specified, then the object must expose a data buffer
#  |  that will be decoded using the given encoding and error handler.
#  |  Otherwise, returns the result of object.__str__() (if defined)
#  |  or repr(object).
#  |  encoding defaults to sys.getdefaultencoding().
#  |  errors defaults to 'strict'.

# In conclusion, dir(), dict and help() are useful built in functions in Python that can be used to get information about objects. They are valuable tools for introspection and discovery.



# Super() keyword in Python is used to refer to the parent class.It is especially useful when a class inherits from multiple parent classes and you want to call a method from one of the parent classes.
# When a class inherits from a parent class,it can override or extend the methods defined in the parent class. However, sometimes you might want to use the parent class method in the child class. This is where the super() keyword comes in handy.
# Here is an example of how to use the super() keyword in a simple inheritance scenario:

# class ParentClass:
#     def parent_method(self):
#         print("Parent method")
# class childClass(ParentClass):
#     def child_method(self):
#         print("Child method")
#         super().parent_method()
# child_object = childClass()
# child_object.child_method()

# In this example, we have a ParentClass with a parent_method and ChildClass that inherits from ParentClass and overrides the child_method. When the child_method is called, it first prints "Child method" and then calls the parent_method using the super() keyword.


# The super() keyword is also useful when a class inherits from multiple parent classes. In this case, you can specify the parent class from which you want to call the method.
#
# class ParentClass1:
#     def parent_method(self):
#         print("Parent method of ParentClass1")
# class ParentClass2:
#     def parent_method(self):
#         print("Parent method of ParentClass2")
#
# class ChildClass(ParentClass1, ParentClass2):
#     def child_method(self):
#         print("Child method of ChildClass1")
#         super().parent_method()
#
# child_object = ChildClass()
# child_object.child_method()


# In this example, the ChildClass inherits from both ParentClass1 and ParentClass2. The child_method calls the parent_method of the first parent class using the super() keyword.

# In conclusion, the super() keyword is useful tool in Python when you want to call a parent class method in a child class.It can be used in inheritance scenarios with a single parent class or multiple class.
#
#
# class Employee:
#     def __init__(self, name, id):
#         self.name= name
#         self.id =id
# class Programmer(Employee):
#     def __init__(self, name, id,lang):
#         super().__init__(name, id)
#         self.lang = lang
#
# rohan = Employee("rohan", 1)
# harry = Programmer("harry", 2, "Python")
#
# print(harry.name,harry.id, harry.lang)



# Magic/Dunder Methods in Python: There are special methods that you can define in your classes, and when invoked, they give you a powerful way to manipulate objects and their behaviours.

# Magic methods also known as "dunders" from the double underscores sorrounding their names, are powerful tools that allow you to customize the behaviour of your classes. They are used to implement special methods such as the addition, subtraction and comparision operators, as well as some more advanced techniques like descriptors and properties.


 # __init__ method is a special method which is automatically invoked when we create a new instance of a class.This method is responsible for setting up the object's initial state, and it is where you would typically define any instance variables that you need. Also  called "constructor", we have discussed this method already

 # __str__ and __repr__ methods: are used to convert an object to a string representation. The str method is used when you want to print out an object, while the repr method is used when you want to get a string representation of an object that can be used to recreate the object.


 # __len__ method is used to get the length of an object. This is useful when you want to be able to find size of data structure such as list or dictionary.

 # __call __ method is used to make an object callable, meaning that you can pass it as a parameter to a function and it will be executed when the function is called. This is an incredibly powerful tool that allows to create objects that behave like functions.
 # These are just  a few of the many magic methods available in Python. They are incredibly powerful tools that allow you to customize the behavior of your objects, and  can make your code much cleaner and easier to understand. So, if you are looking for a way to take your Python code to the next level, take some time to learn about these magic methods.

#Method overriding in Python  is a powerful feature in object-oriented programming that allows us to redefine a method in a derived class. this method in the derived class is said to override the method in the base class. When you create an instance of the derived class and call the overrriden method, the version of the method in the derived class is executed rather than the version in base class.
# In python, method overriding is a way to customise the behavior of a class based on its specific needs. For example
#
# class Shape:
#  def area(self):
#   pass
#
# # In this base class, the area method is defined, but does not have any implementation. If you want to create a derived class that represent a circle, you can override the area method and provide an implementation that calculates the area of a circle.
#
# class Circle(Shape):
#  def __init__(self, radius):
#   self.radius = radius
#  def area(self):
#   return 3.14 * self.radius ** 2
#
# # In this example Circle class inherits from the Shape class, and overrides the area method.The new implementation of the area method calculates the area of the circle, based on its radius.
# # Its important to note that when you override a method, the new implementaion must have the same method signature as the original method.This means that the number and types of arguments, as well as the return type must be the same.
# # Another way to customize the behavior of a class is to call the base class method from the derived class method. To do this you can use the super function. The super function allows you t call the base class method from the derived class method and can be useful when you want to extend the behavior of the base class method rather than replace it.
#
#
#
# class Shape:
#  def area(self):
#   print("Calculating area...")
#
#   # In this base class, the area method prints a message indicating that the area is being calculated. If you want to create a derived class that represents a circle, and you also want to print a message indicating the type of shape, you can use the super function to call the base class method, and add your own message.
#   class Circle(Shape):
#    def __init__(self, radius):
#     self.radius = radius
#
#    def area(self):
#     print("Calculating area of a circle...")
#     super().area()
#     return 3.14 * self.radius * self.radius
#
#    In this example, the circle class overrides teh area method and calls the base class method using the super function. This allows you to extend the behavior of the base class method, while still maintaining its original behavior.
#
# In conclusion, method overriding is a powerful feature in Python that allows you to customize the behavior of a class based on its specific needs. By using method overriding, you can create more robust and reliable code, and ensure that your classes behave in the way that you need them to. Additionally, by using the super function, you can extend the behavior of a base class method, rather than replace it, giving you even greater flexibility and control over the behavior of your classes.

#
# class Shape:
#  def __init__(self, x, y):
#   self.x = x
#   self.y = y
#
#  def area(self):
#   return self.x * self.y
#
#
# class Circle(Shape):
#  def __init__(self, radius):
#   self.radius = radius
#   super().__init__(radius, radius)
#
#  def area(self):
#   return 3.14 * super().area()
#
#
# # rec = Shape(3, 5)
# # print(rec.area())
#
# c = Circle(5)
# print(c.area())

# Operator Overloading is a feature in Python that allows developers to redefine the behavior of mathematical and comparision operators for custom data types. This means that you can use the standard mathematical operators(+, -, *, /,etc.) and comparison operators(>,<, ==, etc.) in your own classes, just as you would for built-in data types like int, float and str.
# operator overloading allows us to create more readable and intuitive code. For instance, consider a custom class that represents a point in 2D space. You could define a method called "add" to add two points together, but using the + operator makes the code more concise and readable.


#
# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def __add__(self, other):
#         return Point(
#             self.x + other.x,
#             self.y + other.y
#         )



# you can overload an operator in Python by defining special methods in your class. These methods are identified by their names, which start and end with double underscores(__).
# + : __add__
# - : __sub__
# * : __mul__
# / : __truediv__
# < : __lt__
# > : __gt__
# == : __eq__

# if you want to overload the + operator to add two instances of a custom clas, you would define the add method:

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def __add__(self, other):
#         return Point(self.x + other.x, self.y + other.y)
#

# Its important to note that operator overloading is not limited to the built-in operators, you can overload any user-defined operators as well.


# Operator overloading is a powerful feature in Python that allows you to create readable and intuitive code.By redefining the behavior of mathematical and comparision operators for custom data types, you can write code that is both concise and expressive. However it is important to use operator overloading wisely, as overloading the wrong operator or using it inappropriately can lead to confusing or unexpected behavior.

#
# class Vector:
#     def __init__(self, i, j, k):
#         self.i = i
#         self.j = j
#         self.k = k
#     def __str__(self):
#         return f"({self.i}i, {self.j}j, {self.k}k)"
#
#
#
#     def __add__(self, x):
#         return Vector(self.i + x.i,  self.j+x.j, self.k+x.k)
# v1= Vector(1, 2, 3)
# print(v1)
#
# v2 = Vector(4, 5, 6)
# print(v2)
#
# print(v1+v2)
#
# print(type(v1+v2))



# Single Inheritance is a type of inheritance where a class inherits properties and behaviors from a single parent class. This is the simplest and most common form of inheritance.
#
# class ChildClass(ParentClass):
#     # class body

# An animal class which contains the attributes and behaviors that are common to all animals.
# class Animal:
#     def __init__(self, name,species):
#         self.name = name
#         self.species = species
#     def make_sound(self):
#         print("Making sound")
#
# # # If we want to create a new class for a specific type of animal, such as dog, we can create a new class name  "Dog" that inherits from the Animal class.
# #
# class Dog(Animal):
#     def __init__(self, name, breed):
#         Animal.__init__(self, name, species="Dog")
#         self.breed = breed
#
#     def make_sound(self):
#         print("bark")
#
#
# class Cat(Animal):
#
#     # Override make_sound()
#     def make_sound(self):
#         print("Meow! Meow!")
#
#     # Add a method specific to Cat
#     def climb(self):
#         print("The cat is climbing.")
#
#     # Add another method
#     def purr(self):
#         print("The cat is purring.")
#
#     # Add another method
#     def catch_mouse(self):
#         print("The cat is catching a mouse.")
#
#
# my_cat = Cat("Whiskers", "Cat")
#
# print("Name:", my_cat.name)
# print("Species:", my_cat.species)
#
# my_cat.make_sound()
# my_cat.climb()
# my_cat.purr()
# my_cat.catch_mouse()
# d = Dog("Dog", "Doggerman")
# d.make_sound()
#
# a = Animal("Dog", "Dog")
# a.make_sound()
# The dog class inherits all the attributes and behavior of the Animal class, including the __init__ method and the make_sound method. Additionally, the Dog class has its own __init__ method that adds a new attribute for the breed of the dog and it also overides the make_sound method to specify the sound that a dog makes.

# Single inheritance is a powerful tool in Python that allows you to create  new classes based on existing classes. It allows you to reuse code, extend it to fit your needs, and make it easier to manage complex systems.


# Multiple Inheritance in Python is a powerful feature in object oriented programming that allows a class to inherit attributes and methods from multiple parent classes.

# class ChildClass(ParentClass1, ParentClass2, ParentClass3):
    #class body

# it is important to note that in case of multiple inheritance,Python follows a method resoultion order (MRO) to resolve conflicts between methods or attributes from different parent classes.
# The MRO method determines the order in which parent classes are searched for attributes and methods.

#
# class Animal:
#     def __init__(self, name, species):
#         self.name = name
#         self.species = species
#     def make_sound(self):
#         print("Making sound")
# class Mammal:
#     def __init__(self, name, fur_color):
#         self.name = name
#         self.fur_color = fur_color
# class Dog(Animal, Mamal):
#     def __init__(self, name, breed, fur_color):
#         Animal.__init__(self, name, species="dog")
#         Mamal.__init__(self, name, fur_color)
#         self.breed = breed
#
#     def make_sound(self):
#         print("Bark")
# d = Dog("tyson", "German Shepherd", "white")
# d.make_sound()


#
# class Employee:
#     def __init__(self, name):
#         self.name = name
#     def show(self):
#         print(f"The name of the employee is {self.name}")
#
#
# class Dancer:
#     def __init__(self, dance):
#         self.dance = dance
#
#     def show(self):
#         print(f"The dance of the employee is {self.dance}")
#
# class DancerEmployee(Employee, Dancer):
#     def __init__(self, dance, name):
#         self.dance = dance
#         self.name = name
# o = DancerEmployee("Dancer","Ashwina")
# print(o.name)
# print(o.dance)
# o.show()
# print(DancerEmployee.mro())


# Multilevel Inheritance is a type of  inheritance in object oriented programming where a derived class inherits from another derived class. This type of inheritance allows to build a hierarchy  of classes where one class bulds upon another,leadning to a more specialised class.

#
# class BaseClass:
#     # Base class code
#
#
# class DerivedClass1(BaseClass):
#     # Derived class 1 code
#
#
# class DerivedClass2(DerivedClass1):
#     # Derived class 2 code
#
#
# class Animal:
#     def __init__(self, name, species):
#         self.name = name
#         self.species = species
#
#     def show_details(self):
#         print(f"Name: {self.name}")
#         print(f"Species: {self.species}")
#
#
# class Dog(Animal):
#     def __init__(self, name, breed):
#         Animal.__init__(self, name, species="Dog")
#         self.breed = breed
#
#     def show_details(self):
#         Animal.show_details(self)
#         print(f"Breed: {self.breed}")
#
#
# class GoldenRetriever(Dog):
#     def __init__(self, name, color):
#         Dog.__init__(self, name, breed="Golden Retriever")
#         self.color = color
#
#     def show_details(self):
#         Dog.show_details(self)
#         print(f"Color: {self.color}")
#
# dog = GoldenRetriever("Max", "Golden")
# dog.show_details()
#
#
#
# o = Dog("tommy", "Black")
# o.show_details()
# print(GoldenRetriever.mro())


# Hybrid inheritance is a combination of multiple inheritance and single inheritance in object-oriented programming. It is a type of inheritance in which multiple inheritance is used to inherit the properties of multiple base classes into a single derived class, and single inheritance used to inherit the properties of the derived class into a sub derived class.
#
# class BaseClass1:
#     #attributes and methods
# class BaseClass2:
#     #attribute and methods
# class DerivedClass(BaseClass1, BaseClass1):
#      #attribute and methods


#
# class Human:
#     def __init__(self, name,age):
#         self.name = name
#         self.age = age
#     def show_details(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
# class Person(Human):
#     def __init__(self, name, age, address):
#         Human. __init__(self, name, age)
#         self.address = address
#
#     def show_details(self):
#         Human.show_details(self)
#         print("Address", self.address)
#
# class Program:
#     def __init__(self, programm_name, duration):
#         self.programm_name = programm_name
#         self.duration = duration
#     def show_details(self):
#         print("Program Name:", self.programm_name)
#         print("Duration:", self.duration)
# class Student(Person):
#     def __init__(self, name, age, address, program):
#         Person.__init__(self, name, age, address)
#         self.program = program
#
#     def show_details(self):
#         Person.show_details(self)
#         self.program.show_details()
#
#
# # In this example, the Student class inherits from the Person Class, which in turn inherits from the Human Class. The Student class also has an association with the Program Class. This is example of Hybrid Inheritance in action, as it uses both Single inheritance and Association to acheivne the desired inheritance structure.
#
# program = Program("Computer Science", 4)
# student = Student("Shankar Pandey", 38, "Lamachaur", program)
# student.show_details()



# Hierarchical Inhereitance is a type of inheritance where multiple subclasses inherit from single base class. In other words, a single base class acts as a parent class for multiple subclasses. This is a way of establishing relationships between classess in hierachical manner
# class Animal:
#     def __init__(self, name):
#         self.name = name
#
#     def show_details(self):
#         print("Name:", self.name)
#
# class Dog(Animal):
#     def __init__(self, name, breed):
#         Animal.__init__(self, name)
#         self.breed = breed
#
#     def show_details(self):
#         Animal.show_details(self)
#         print("Species: Dog")
#         print("Breed:", self.breed)
#
# class Cat(Animal):
#     def __init__(self, name, color):
#         Animal.__init__(self, name)
#         self.color = color
#
#     def show_details(self):
#         Animal.show_details(self)
#         print("Species: Cat")
#         print("Color:", self.color)
#
#
# dog = Dog("Max", "Golden Retriever")
# dog.show_details()
# cat = Cat("Luna", "Black")
# cat.show_details()


# The Time module in Python provides a set of functions to work with time related operations, such as timekeeping, formatting and time conversions.This module is part of the Python Standard Library and is available in Python installations, making it a convenient and essential tool for a wide range of applications.


# time.time() function returns the current time as a floating point number, representing the number of seconds since the epoch (the point in time when the time module was initialised). The returned value is based on the computercast(, 's system clock and is affected by time adjustments made by the operating system such as daylight saving time)


# import time
# print(time.time())


# time.sleep() function suspends the execution of the current thread for a specified number of seconds. This function can be used to pause the program for a certain period of time, allowing other parts of the program to run, or to synchronise the execution of multiple threads.
#
# import time
#
# print ("Start:", time.time())
# time.sleep(5)
# print("End:", time.time())

# We cna notice that the function time.sleep() suspends the execution of the program for 5 seconds allowing other parts of the program to run during that time.

# time.strftime() formats a time value as a string, based on a specified format. This function is particularly useful for formatting dates and times in a human-readable format, such as for display in a GUI, a log file, or  a report.
#
# import time
#
# t= time.localtime()
# formatted_time = time.strftime("%Y-%m-%d-%H-%M-%S", t)
#
# print(formatted_time)



# The time module in Python provides a set of functions to work with time-related operations suchas timekeeping, formatting and time conversions.Whether you are writing a script, a library or an application, the time module is a powerful tool that can help you perform time related tasks with ease and efficiency.
# import time
#
# def usingWhile():
#   i = 0
#   while i<50000:
#     i = i +1
#     print(i)
#
# def usingFor():
#   for i in range(50000):
#     print(i)
#
# init = time.time()
# usingFor()
# t1 = time.time() - init
# init = time.time()
# usingWhile()
# print(time.time() - init)
# print(t1)
#
#
# print(4)
# time.sleep(3)
# print("This is printed after 3 seconds")
#
# t = time.localtime()
# formatted_time = time.strftime("%Y-%m-%d %H:%M:%S", t)
#
# # print(formatted_time)

# Creating Command Line Utilities in Python

# Command Line utilities are programs that can be run from the terminal or command line interface and they are essential part of many developmental workflows. In python, we can create our own command line utilities using the built-in argparse module

#
# import argparse
# parser = argparse.ArgumentParser()
# #add command line arguments
# parser.add_argument("arg1", help="description of argument 1")
# parser.add_argument("arg2", help="description of argument 2")
#
#
# # parse the arguments
# args = parser.parse_args()
#
# #use the arguments in the code
#
# print(args.arg1, args.arg2)


# Adding Optional arguments
#
#
# import argparse
#
# parser = argparse.ArgumentParser()
#
# parser.add_argument("-o", "--optional", help="description of optional argument", default="default_value")
#
# args = parser.parse_args()
#
# print(args.optional)
#


# Adding positional arguments

# The following example shows how to add a positional argument to your command line utility.


# import argparse
# parser = argparse.ArgumentParser()
# parser.add_argument("positional", help="description of positional argument" )
# args = parser.parse_args()
# print(args.positional)


# Adding arguments with type
    # The following example shows how to add an argument with a specified type:
# import argparse
#
# parser = argparse.ArgumentParser()
#
# parser.add_argument("-n", type=int, help="description of integer argument")
#
# args = parser.parse_args()
#
# print(args.n)


# Conclusion : Creating command line utilities in Python is a straightforward and flexible process thanks to the argparse module. With a few lines of code, you can create powerful and customizable command line tools that can make your development workflow easier and more efficient. Whether you're working on small or large applications.


# The walrus operator in Python is a new addition to Python 3.8 and allows you to assign a value to a variable within an expresion. This can be useful when you need to use a value multiple times in a loop but dont want to repeat the calculation.

# The walrus operator is represented by the := syntax and can be used in a variety of contexts including while loops and if statements.


#
# numbers =[1,2,3,4,5]
#
# while(n:=len(numbers))>0:
#     print(numbers.pop())


# In this example the length of the numbers list is assigned to the variable n using the walrus operator. the value of n is then used in the condition of the while loop, so that the loop will continue to execute until the numbers list is empty.

# Another example using the Walrus operator in an if statement:
# names =["John", "Jane", "Michael", "David"]
#
# if(name := input("Please enter your name")) in names:
#         print(f"Hello {name}!")
# else:
#         print("Name not detected")


# walrus operator :=

# new to Python 3.8
# assignment expression aka walrus operator
# assigns values to variables as part of a larger expression

# happy = True
# print(happy)

# print(happy := True)

# foods = list()
# while True:
#   food = input("What food do you like?: ")
#       if food == "quit":
#           break
# #   foods.append(food)
#
# foods = list()
# while (food := input("What food do you like?: ")) != "quit":
#     foods.append(food)


# In this example the user is assigned to the variable name using the Walrus Operator. the value of name is used in the if statement to determine whether it is in the names list. If it is the corresponding message isprinted, otherwise a different message is printed.

# It is important to note that the Walrus operator should be used sparingly as it can make code less readable if overused.

# In conclusion the walrus operator is useful tool for Python Developers to have in their toolkit. It can help streamline code and reduce duplication, but it should be used with care to ensure code readbility and maintainability.

# a = True
# print(a:=False)


# Shutil Module in python provides a higher level interface for working with files and directories. The name "shutil" is short for shell utitlity. It provides a convenient and efficient way to automate tasks that are commonly performed on files and directories

# import shutil

# Following functions are some of the most commonly used functions in shutil module.

# .shutil.copy(src, dst): This function copies the file located at src to a new location specified by dst. If the destination location already exists, the original file will be overwritten.
# shutil.copy2(src,dst): This function is similar to shutil.copy, but it also preserces more meta data about the original file such as timestamp.
# shutil.copytree(src,dst): This function recursively copies the directory located at src to new location specified by dst.If the destination location already exists, the original directory will be merged with it.
# shutil.move(src, dst): this function moves the file located at src to a new location specified by dst. The function is equivalent to renaming a file most case.
# shutil.rmtree(path): this function recursively deletes the directory located at path, along with all of its contents. This function is similar to using the rm -rf command in a shell.


# import shutil
# # copying a file
# shutil.copy("src.txt","dst.txt")
# print("File Copied")


# Copying a directory
# shutil.copytree("src_dir", "dst_dir")

# Moving a file
# # shutil.move("src.txt", "dst.txt")
## shutil.rmtree("dir")
#
#
# the shutil module provides a simple and efficient way to perform common file and directory-related tasks in Python. Whether you need to copy, move, delete, or preserve metadata about files and directories, the shutil module has you covered.
#
# In conclusion, the shutil module is a powerful tool for automating file and directory-related tasks in Python. Whether you are a beginner or an experienced Python developer, the shutil module is an essential tool to have in your toolbox.
#
# # Deleting a directory


# Requests module in python is an http library that enables developers to send HTTPs request in Python.This module enables us to send HTTP requests using Python code and makes it possible to interact with APIs and web services.

# pip install requests


# Once we have installed Request module, we can start using it to send HTTP request.
#
# import requests
# response = requests.get("https://en.wikipedia.org/wiki/Main_Page")
# print(response.text)

#
#
# import requests
#
# headers = {
#     "User-Agent": "PythonLearningApp/1.0 (learning project)"
# }
#
# response = requests.get(
#     "https://en.wikipedia.org/wiki/Main_Page",
#     # headers=headers
# )
#
# print(response.text)



# Post Request: It sends a POST request to a web service and includes a custom header.


# import requests
#
# url = "https://httpbin.org/post"
# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36",
#     "Content-Type": "application/json"
# }
# data = {
#     "username": "myusername",
#     "password": "mypassword"
# }
#
# response = requests.post(url, headers=headers, json=data)
#
# print(response.text)



# bs4 Module
# There is another module called BeautifulSoup which is used for web scraping in Python. I have personally used bs4 module to finish a lot of freelancing task.



# Generators in python are special type of functions that allows us to create an iterable sequence of values. A generator function returns a generator object, which can be used to generate the values one by one as you iterate over it. Generators are powerful tool for working with large or complex data sets, as they allow you to generate the values on the fly, rather than having to create and store the entire sequence in memory.

# Creating a generator: we can create a generator using the yield statement in a funciton. The yield statement returns a value from the generator and suspends the execution of the funciton until next value is requested.

# def my_generator():
#     for i in range(5):
#         yield i
# gen = my_generator()
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))

# the generator function returns a generator object which can be used to generate the values in the range of 0-4. the next() function is used to request the next value from the generator and the generator resumes its execution until it encounter another yield statement or until it reaches the end of the function.

# Generators offer several benefits over other types of sequences, such as lists, tuples and sets.One of the main benefits of generators is that they allow us to generate the values on-the-fly, rather that having to create and store the entire sequence in the memory. This makes generators a powerful tool for working with large or complex data sets, as you can generate the values as you need them, rather than having to store them all in memory at once.

# Another benefit of generators is that they are lazy, which means that the values are generated only when they are requested.this allows you to generate the values in more efficient and memory-friendly manner as you dont have to generate all the values up front.


# Function Caching is a technique for improving the performance of a program by storing the results of a function call so that you can reuse the results instead of recomputing them every time the function is called. This can be particularly useful when function is computationally expensive, or when the inputs to function are unlikely to change frequently.

# In python, function caching can be achieved using the functions. Iru_cache decorator. The functools.Iru_cache decorator is used to cache the results of a functions so that you can reuse the results instead of recomputing them every time the fucntion is called.

# import functools
# @functools.lru_cache(maxsize=None)
# def fib(n):
#     if n < 2:
#         return n
#     return fib(n - 1) + fib(n - 2)
# print(fib(20))

# The functools.lru_cache decorator is used to cache the results of the fib function. The maxsize parameter is used to specify the maximum number of results to cache. If the maxsize is set to None, the cahce will have an unlimited size.

# Function caching can have a significant impact on the perfomrance of program, particularly for computationally expensive functions.By caching the results fo a function you can avoid having to recompute the results everytime the function is called which can save a significant amount of time and computaitonal resources.

# Another benefit of function caching is that it can simplify the code of program by removing the need of manually cache the results of a funciton. With the functools.lru_cache decorator, the caching is handled automatically, so we can focus on wrting the core logic of our program.

# Fucntion Caching is a techniques for improving the performance of a program by storing the results of a function so that we can reuse the results instead of recomputing them everytime the function is called. In Python 3 the function caching can be  achieved using the functools.lru_cache decorator, which provides an easy and efficient way to cache the results of a function. Whether you're writing a computationally expensive program, or just want to simplify your code, function caching is a great technique to have in your toolbox.

#
# from functools import lru_cache
# import time
#
#
# @lru_cache(maxsize=None)
# def fx(n):
#     time.sleep(5)
#     return n * 5
#
#
# print(fx(20))
# print("done for 20")
# print(fx(2))
# print("done for 2")
# print(fx(6))
# print("done for 6")
#
# print(fx(20))
# print("done for 20")
# print(fx(2))
# print("done for 2")
# print(fx(6))
# print("done for 6")
# print(fx(61))
# print("done for 61")
# # Output: 6765

# Regular expression or "regex" for short are a powerful tool for working with strings and text data in Python.They allow you to match and maniputlate strings based on patterns, making it easy to perform complex strings operations with just a few lines of code.


# MetaCharacters in regular expression
#
#
# []  Represent a character class
# ^   Matches the beginning
# $   Matches the end
# .   Matches any character except newline
# ?   Matches zero or one occurrence.
# |   Means OR (Matches with any of the characters
#     separated by it.
# *   Any number of occurrences (including 0 occurrences)
# +   One or more occurrences
# {}  Indicate number of occurrences of a preceding RE
#     to match.
# ()  Enclose a group of REs




# Importing re Package : In python regular expressions are supported by the re module.
# improt re


# re.search() method either returns None(if the pattern does not match), or a re.MatchObject that contains information about the matching part of the string. This method stops after the first matching part of the string. This method stops after the first match, so this is best suited for testing a regular expression more than extracting data. We can re.search method like this to search for a pattern in regular expression.

# Define a regualr expression

# pattern = r"expression"
# # Match the pattern against a string
# text = "Hello World"
# match = re.search(pattern, text)
# if match:
#     print("match found")
# else:
#     print("no match found")



# Searching for a pattern in re using re.findall() Method

# you can also use the re.findall function to find all occurrences of pattern in a string.
#
# import re
# pattern = r"cat|hat"
# text = "The cat is in the hat ."
#
# matches = re.findall(pattern, text)
# print(matches)

#
# # https://regexr.com/
# import re
#
# pattern = r"[A-Z]+yclodne"
# text = '''Cyclone Dumazile was a strong tropical cyclone in the South-West Indian Ocean that affected Madagascar and Réunion in early March 2018. Dumazile originated from a cyclone Dyclone low-pressure area that formed near Agaléga on 27 February. It became a tropical disturbance on 2 March, and was named the next day after attaining tropical storm status. Dumazile reached its peak intensity on 5 March, with 10-minute sustained winds of 165 km/h (105 mph), 1-minute sustained winds of 205 km/h (125 mph), and a central atmospheric pressure of 945 hPa (27.91 inHg). As it tracked southeastwards, Dumazile weakened steadily over the next couple of days due to wind shear, and became a post-tropical cyclone on 7 March
#
# '''
#
# match = re.search(pattern, text)
# print(match)
#
# matches = re.finditer(pattern, text)
# for match in matches:
#   print(match.span())
#   print(text[match.span()[0]: match.span()[1]])



# Async IO in Python

# Asynchronous I/O, or async for short is a programming pattern that allows for high-performance I/O operations in a concurrent and non-blocking manner. In Python, async programming is achieved through the use of the asyncio module and asynchronous functions.
#
# import asyncio
# async def my_async_function():
#     #asynchrounous code here
#     await asyncio.sleep(2)
#     return "Hello , Async World"
#
# async def main():
#     result = await my_async_function()
#     print(result)
# asyncio.run(main())
#
# # Another way to schedule task concurrently is as follows:
#
# L = await asycio.gather(my_async_function(), my_async_function(), my_async_function())
# print(L)
#
#
# # Async IO is a powerful progarmming pattern that allows for higher-performance and concurrent I/O operations in Python. With the asyncio module and asynchronous functions, you can write efficient and scalable code that can handle large amounts of data and I/O operations without blocking the main thread.Whether you are working on web applicaitons, network services, or data processing pipelines, async IO is an essential tool for Python developer.
# import asyncio
#
# async def function1():
#     await asyncio.sleep(1)
#     print("hello1")
#
# async def function2():
#     await asyncio.sleep(1)
#     print("hello2")
#
# async def function3():
#     await asyncio.sleep(1)
#     print("hello3")
#
# async def main():                     # <-- unindented
#     L = await asyncio.gather(
#         function1(),
#         function2(),
#         function3(),
#     )
#     print(L)
#
# asyncio.run(main())                   # <-- actually call it


# async def main():
#     task = asyncio.create_task(function1())
#     # await  function1()
#     await function2()
#     await  function3()
# #
# asyncio.run(main())

# if __name__ == "__main__":
#     asyncio.run(main())

# Multithreading is a technique in programming that allows multiple threads of execution to run concurrently within a single process. In Python, we can use the threading module to implement multithreading. In this tutorial, we will take a closer look at the threading module and its various functions and how they can be used in Python.

# Import Threading


# import threading

# To create thread, we need to create a Thread object and then call its start() method. The start() method runs the thread and then to stop the execution, we use the join() method. Here's  how we can create a simple thread.

# import threading
# def my_func():
#     print("Hello from thread", threading.current_thread().name)
#     thread = threading.Thread(target=my_func)
#     thread.start()
#     thread.join()
#
# # my_func()


# Functions: therea are some commonly used functions in the threading module:

# threading.Thread(target, args): this function creates a new thread that runs the target function with the specified arguments.
# threading.Lock(): this function creates a lock that can be used to synchronise access to shared resources between threads.


# Creating multiple threads: Creating multiple threads is a commin approach to using multithreading in Python. The idea is to create a pool of workers threads and then assign tasks to them as needed. This allows you to take advantage of multiple CPU cores and process tasks in parallel.
# import threading
#
# def thread_task(task):
#     # Do some work here
#     print("Task processed:", task)
#
# if __name__ == '__main__':
#     tasks = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#
#     threads = []
#     for task in tasks:
#         thread = threading.Thread(target=thread_task, args=(task,))
#         threads.append(thread)
#         thread.start()
#
#     for thread in threads:
#         thread.join()


# When working with multithreading in python, locks can be used to synchronise access to shared resources among multiple threads. A lock is an object that acts as a semaphore, allowing only one thread at a time to execute  a critical selection of code.the lock is released when the thread finishes executing the critical section.
#
# import threading
#
# def increment(counter, lock):
#     for i in range(1000):
#         lock.acquire()
#         counter += 1
#         lock.release()
# if __name__ == '__main__':
#     counter = 0
#     lock = threading.Lock()
#
#     threads = []
#     for i in range(2):
#         thread = threading.Thread(target=increment, args=(counter, lock))
#         threads.append(thread)
#         thread.start()
#
#     for thread in threads:
#         thread.join()
#
#     print("Counter Value", counter)
#

# as you can see the threading module provides a simple and efficient way to implement multithreading in Python. Whether you need to create a new thread, run a function across multiple input values, or synchronise access to shared resources, the threading module has you covered.


# In conclusion, the threading module is powerful tool for parallelizing code in python.Whether you are a beginner or an experienced Python developer, the threading module is an essential tool to have in your toolbox. With multi threading you can take advantage of multiple CPU cores and significantly improve the performance of your code.


import threading
import time

# indicates some task being done

def func(seconds):
    print(f"Sleeping for {seconds} seconds...")
    time.sleep(seconds)


time1 = time.perf_counter()
# Normal code
# func(4)
# func(3)
# func(2)
# func(1)
#
# time2 = time.perf_counter()
#
# print(time2 - time1)


# same code using threads
t1= threading.Thread(target=func, args=[4])
t2= threading.Thread(target=func, args=[2])
t3= threading.Thread(target=func, args=[1])

t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()


time2 = time.perf_counter()

print(time2 - time1)
