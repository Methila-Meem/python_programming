# 29. Convert String to Uppercase/Lowercase
# Question: Write a function that converts a given string to uppercase or lowercase.
# Hint: Use built-in string functions like toUpperCase() or toLowerCase().
# Sample Input: "hello"
# Sample Output (Uppercase): "HELLO"


string= input("Enter string: ")
choice= input("Enter uppercase or lowercase to covert into: ")

if choice=='upper':
	print("(Uppercase):", string.upper())
else:
	print("(Lowercase):", string.lower())





