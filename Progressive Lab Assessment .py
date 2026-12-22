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


