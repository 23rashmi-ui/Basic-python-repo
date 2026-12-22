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
#Problem Statement 
#Scenario: Online Shopping – Product Price Prediction and Product Category Identification
#An online shopping company wants to use Machine Learning to analyse product information. As a Python developer, you are assigned to develop models that predict product prices and identify product categories based on available product data.
#Perform the following tasks:
#1. Create a Python program using a real-world AI application (such as product recommendations or voice-based shopping assistance) and demonstrate its working using a simple input and output 
# AI-Based Product Recommendation System

products = {
    "mobile": ["Samsung Phone", "iPhone", "OnePlus Phone"],
    "laptop": ["HP Laptop", "Dell Laptop", "Lenovo Laptop"],
    "shoes": ["Nike Shoes", "Adidas Shoes", "Puma Shoes"]
}
# User input
choice = input("What product do you want? ")

# Recommendation
if choice.lower() in products:
    print("Recommended Products:")
    for item in products[choice.lower()]:
        print(item)
else:
    print("Sorry! No products available.")
#output:
What product do you want? mobile
Recommended Products:
Samsung Phone
iPhone
OnePlus Phone
What product do you want? iphone
Sorry! No products available.

#2. Create a Pandas DataFrame containing the following dataset and identify the input and output variables.
#Product size (inches)	Weight (kg)	Price (₹)
10	1.2	1200
12	1.5	1500
14	1.8	1800
16	2.0	2100
18	2.3	2400
20	2.5	2700
22	2.8	3000
#3. Implement a Linear Regression model using the dataset, train it and predict the price of a product having a size of 15 inches and weight of 1.9 kg.
#4. Create a Pandas DataFrame containing product details with product weight and surface type (1 = Smooth, 0 = Rough) to distinguish between two product categories (Glass Bottle and Plastic Bottle).
#Weight (g)	Surface type	Category
500	1	Glass Bottle
550	1	Glass Bottle
600	1	Glass Bottle
650	1	Glass Bottle
100	0	Plastic Bottle
150	0	Plastic Bottle
200	0	Plastic Bottle
250	0	Plastic Bottle
#5. Implement a Decision Tree Classification model using the dataset and predict the category of new products having weights 520 g, 180 g and 620 g with surface types 1, 0 and 1 respectively.


