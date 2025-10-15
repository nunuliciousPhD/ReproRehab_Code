#week1

#write a  for loop that iterates through 1-10 and prints 
for number in range(1,11):
    print(number)
    

 #for loop 10-30 printing numbers divisible by 5
for number in range(10,31):
    if number % 5 == 0:
        print(number)   


#while loop counts 1:10, stops after 10, prints results 
Q2number = 1 #initialize counter
while Q2number <= 10: #the condition
    print(Q2number)
    Q2number += 1 #prints in increment


#while loop random 0:1, exit when >0.7
import random

Q3number = 0 #initialize
while True:
    Q3number = random.random() #generate random number from 0.0 to 1.0
    print(f"Generated number: {Q3number}")  

    if Q3number > 0.7: #condition to exit loop
        print("Number is greater than 0.7, exiting loop.")
        break  #exit loop


#create a list of squares of numbers from 1:10
for number in range(1,11):
    square = number ** 2 #designate square
    print(f"The square of {number} is {square}")


    #tranpspose a matrix
    #Given [[1,A], [2,B], [3,C]] return [[1,2,3], [A,B,C]]
matrix = [[1, 'A'], [2, 'B'], [3, 'C']]
transposed = [] #initialize empty list for transposed matrix
for i in range(len(matrix[0])): #iterate over columns
    new_row = [] #initialize new row for transposed matrix
    for row in matrix: #iterate over rows
        new_row.append(row[i]) #append element to new row
    transposed.append(new_row) #append new row to transposed matrix
print(transposed) #print transposed matrix


#convert. Turn a list [1, 2, 2, 3, 4, 4, 5] into {1, 2, 3, 4, 5} using a set
original_list = [1, 2, 2, 3, 4, 4, 5]
converted_set = set(original_list) #convert list to set
print(converted_set) #print the set


#if 2 and 5 are in the set {1, 2, 3}, print appropriate message
sample_set = {1, 2, 3}
target = [2, 5]
search = {target: False for target in target} #use dictionary to track status
for item in sample_set:
    for target in target:
        if item == target:
            print(f"{target} is in the set.")
        else:
            print(f"{target} is not in the set.")


# alternative approach for membership check
my_set = {1, 2, 3} 
targets = [2, 5] # Values to check
found = {}  # Dictionary to store results
for target in targets:
    found[target] = False #initialize with False

# Iterate through the set
for item in my_set:
    for target in targets:
        if item == target:
            found[target] = True

# Print results
for target in targets:
    print(f"{target} is in the set: {found[target]}")


    #last question, create unique pairs from a list 
    # Define the list
my_list = [1, 2, 3]
pairs = set() # Create an empty set to store pairs

# Use nested loops to generate all unique unordered pairs
for i in range(len(my_list)):
    for j in range(i + 1, len(my_list)):  # ensures no repeats (i < j)
        pair = frozenset({my_list[i], my_list[j]})  # unordered, hashable set
        pairs.add(pair)

# Display the result
print(pairs)
