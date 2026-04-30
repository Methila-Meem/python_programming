# # Remove duplitcates
#
# def removeDup(inlist):
#
#     sorter= set()
#     newlist= []
#     for i in inlist:
#         if i not in sorter:
#             sorter.add(i)
#             newlist.append(i)
#
#     return newlist
#
# enlist=input("Enter numbers:")
# inlist=list(map(int, enlist.split()))
#
# print("The list after removing duplicate: ", removeDup(inlist))


# #First Non-repeating character
#
# def search(string):
#
#     charCounter= {}
#
#     for s in string:
#         charCounter[s] = charCounter.get(s, 0) + 1
#
#     for s in string:
#         if charCounter[s]==1:
#             return f"The first non-repeating character is {s}"
#
#     return "No chracter found."

# inString = input("Enter the word: ")
# print(search(inString))

# Substring Search

# def searchStr(haystack, needle):
#
#     if len(needle) == 0:
#         return 0
#     n = len(haystack)-len(needle)+1
#
#     for i in range (0, n):
#         if haystack[i:i+len(needle)] == needle:
#             return i
#     return -1
#
# hayStack= input("Enter the main string: ")
# needle = input("Enter the substring: ")
#
# print("The index of substring: ", searchStr(hayStack,needle))

# #Pattern Matching Using Regex
#
# import re
#
# def validEmail(email):
#
#     pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,3}$'
#
#     if re.match(pattern, email):
#         return "valid."
#     else:
#         return "not valid."
#
#
# entry = input("Eenter the email address: ")
#
# print("The entered email address is", validEmail(entry))

# #Aanagrams
#
# def checkAnagrams(string1, string2):
#
#     counter = {}
#
#     for char in string1:
#         if char in counter:
#             counter[char]+=1
#         else:
#             counter[char]=1
#
#     for char in string2:
#         if char in counter:
#             counter[char]-=1
#         else:
#             return "not anagrams"

#     for count in counter.values():
#         if count!=0:
#             return "not  anagrams"
#
#     return "anagrams"
#
# str1=input("Enter first word: ")
# str2=input("Enter first word: ")
#
# print("Given words are",checkAnagrams(str1,str2))

# #Loggest prefix
#
# def findPrefix(strings):
#
#     if not strings:
#         return "No words found."
#     prefix = strings[0]
#
#     for word in strings:
#         while not word.startswith(prefix):
#             prefix = prefix[:-1]
#
#         if not prefix:
#             return "No prefix found"
#     return prefix
#
# inStr=input("Enter the words: ")
# strings=list(inStr.split())
#
# print(findPrefix(strings))


# # Remove Duplicates from Sorted Array
#
# def removeDuplicate(elements):
#
#     if not elements:
#         return 0
#
#     tracker= set()
#     sorted = list()
#
#     for n in elements:
#         if n not in tracker:
#             tracker.add(n)
#             sorted.append(n)
#
#     return len(sorted)
#
# data = input("Enter elements: ")
# element=list(map(int, data.split()))
#
# print(f"Length of the new array is {removeDuplicate(element)}")

# #Move Zeros to the End
#
# def moveZeros(elements):
#
#     zeros = []
#     numbers = []
#
#     for n in elements:
#         if n == 0:
#             zeros.append(n)
#         else:
#             numbers.append(n)
#
#     return numbers + zeros
#
# data=input("Enter the elements: ")
# elements=list(map(int, data.split()))
#
# print(moveZeros(elements))

# # Rotate to right
#
# def shiftRight(numbers, k):
#
#     k = k%len(numbers)
#
#     if k==0:
#         return numbers
#
#     newlist = numbers[-k:]+numbers[:-k]
#     return newlist
#
# data=input("Enter the elements: ")
# step = int(input("Enter the steps: "))
#
# elements=list(map(int, data.split()))
# print(shiftRight(elements, step))

# Find Second Largest and Second Smallest

# data=input("Enter the elements: ")
# elements=list(map(int, data.split()))
#
# elements.sort()
#
# print(elements)
#
# print(f"The second largest number is {elements[-2]} and second smallest number is {elements[1]}")

#Pair with given sum in sorted array

# def findPair(numlist, target):
#
#     left = 0
#     right = len(numlist)-1
#
#     while left < right:
#         currentSum = numlist[left]+numlist[right]
#
#         if currentSum == target:
#             return numlist[left], numlist[right]
#         elif currentSum<target:
#             left+=1
#         else:
#             right-=1
#     return "No pair found."
#
# entry=input("Eenter the numbers: ")
# numbers=list(map(int, entry.split()))
# target = int(input("Enter target sum: "))
#
# print(findPair(numbers,target))

#Remove element from array in-place

# def remover(numlist, target):
#
#     for num in numlist:
#         if num==target:
#             numlist.remove(num)
#
#     return numlist
#
# entry=input("Eenter the numbers: ")
# numbers=list(map(int, entry.split()))
# target = int(input("Enter enlement to remove: "))
#
# print(remover(numbers,target))

#Check if array is a palindrome
#
# entry=input("Eenter the elements: ")
# numbers=list(map(int, entry.split()))
#
# def palindrome(arr):
#     reverseArr = arr[::-1]
#     if reverseArr == arr:
#         return "Array is palindrome."
#     else:
#         return "Not palindrome."
#
# print(palindrome(numbers))






