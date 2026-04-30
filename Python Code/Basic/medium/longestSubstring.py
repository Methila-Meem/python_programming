"""
Longest Substring Without Repeating Characters

Title: Given s, return length of the longest substring without repeating characters.
Outline: Sliding window with a map from char → last index; move window start past last seen positions.
Complexity: O(n) time, O(min(n, charset)) space.

"""

def longestSubstring_noRepeat(string):
    n = len(string)
    start = 0
    maxLen = 0
    lastSeen = {}

    for i in range(n):
        sub = string[i]

        if sub in lastSeen and lastSeen[sub] >= start:
            start =  lastSeen[sub]+1

        lastSeen[sub]=i

        currentLen = i - start +1
        if currentLen > maxLen:
            maxLen = currentLen

    return maxLen


if __name__ == "__main__":

    s = input("Enter the string: ")
    print(f"Longest length of the non repeating substring is : {longestSubstring_noRepeat(s)}")
