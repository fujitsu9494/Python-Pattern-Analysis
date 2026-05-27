#!/usr/bin/env python3
# This program calculates the largest product of adjacent digits in a given sequence.


# main logic 
def largest_product(sequence, length):

	# Input validation 
	if length >len(sequence):
		raise ValueError("Length adjacent digit cannot be greater than the length of the sequence")
	if length <0:
		raise ValueError("length cannot be negative")
	if not sequence.isdigit():
		raise ValueError("sequence must contain only digit")

	#Initialize max product 
	max_product = 0

	#main logic 
	for i in range(len(sequence) - length + 1): #calculate total no of possible combination
		product = 1 # because we are multiplying if not will be zero
		
	for digit in sequence [i:i+length]: #loop through each digit in the current combination 
		product *= int(digit) # product = product* int(digit)
	
	if product > max_product: #if the current is greater than the max product, update the max product
		max_product = product 

	return max_product #return the max product after looping through the  combination


#Example usage 
#sequence = "1234567"
#length =2

sequence = input("Enter a sequence of digits:") #string
length = int(input("Enter the length of adjacent digits:")) #cast as integer

try:
	print("the largest product of your input is:", largest_product(sequence, length))
except ValueError as error:
	print("oops an error occurred:", error)

#print(largest_product(12,-3))