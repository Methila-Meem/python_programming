# 4. Find the First Non-Repeating Character in a String
# Question: Write a program to find the first non-repeating character in a string.
# Hint: Use a hash map to count occurrences of each character.
# Sample Input: "swiss"
# Sample Output: "w"


def firstUniqueLetter(string):

    char_count = {}

    # Populate the dictionary with character counts
    for char in string:
        char_count[char] = char_count.get(char, 0) + 1

    # Find and return the first character with a count of 1
    for char in string:
        if char_count[char] == 1:
            return char
    return "No unique letter found."

i_string=input("Enter the string:")
print("The first unique letter is ", firstUniqueLetter(i_string))