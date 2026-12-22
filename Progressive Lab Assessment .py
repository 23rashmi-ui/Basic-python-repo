'''1.A video site stores the tags of a video in one string, separated by commas. The site splits the tags into a list and joins them again with a dash for the web link. It also checks the first tag.
tags = "python,coding,fun" '''
# 1. Split the string at commas and print the list.
tags = "python, coding, fun"
tag_list = tags.split(",")
print("Split:",tag_list)
#output:
Split:  ['python', 'coding', 'fun']

#2. Join ["python", "coding", "fun"] with "-" and print it.
joined_tags = "_".join(["python", "coding", "fun"])
print("joined:", joined_tags)
#output:
joined: pyhon-coding-fun

3. Print the tags in Title Case.
print("Titel_case:", tags.title())
#output:
Title Case: Python,Coding,Fun

#4. Print True if the tags start with "python".
print("Starts with python:", tags.startswith("python"))
#output:
Starts with python:True

#2. A student is practising for a maths lab test.To save typing, she imports the math module with the short name m.She uses it for pi, power and factorial.'''
 
#1. Import math.
  import math as m
 # 2. Print the value of pi.
  print("Value of Pi:",m.pi)
  #output:
Value of Pi: 3.141592653589793
   # 3. Print 2 raised to the power 5 using 
print("Power:", m.pow(2, 5))
#output:
Power: 32.0
# 4. Print the factorial of 4.
print("Factorial:", m.factorial(4))
#output:
Factorial: 24


