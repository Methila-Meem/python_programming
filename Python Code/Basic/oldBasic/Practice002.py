# #Maximum sum subarray of size K
#
# def maxSumSubstring(arr, size):
#
#     l = len(arr)
#     if l < size:
#         return "Invalid size."
#
#     sumWindow = sum(arr[:size])
#     maxWindow = sumWindow
#
#     for i in range(size, l):
#         sumWindow = sumWindow + arr[i]- arr[i-size]
#         if sumWindow > maxWindow:
#             maxWindow = sumWindow
#     return maxWindow
#
# entry=input("Enter array elements: ")
# numbers=list(map(int, entry.split()))
# size=int(input("Enter substring size; "))
#
# print(maxSumSubstring(numbers, size))

# #Longest substring without repeating characters
#
# def longestSusblength(str):
#     seen = set()
#     start = 0
#     longest = 0
#
#     for i in range(len(str)):
#         while str[i] in seen:
#             seen.remove(str[start])
#             start+=1
#         seen.add(str[i])
#         longest=max(longest, i-start+1)
#
#     return longest
#
# entry=(input("Eenter the string: "))
# print(longestSusblength(entry))

# # Count frequency of elements
#
# entry=input("Enter elements: ")
# numbers=list(map(int, entry.split()))
#
# numCounter = {}
#
# for num in numbers:
#     numCounter[num] = numCounter.get(num, 0)+1
#
# print(numCounter)

# # Find Duplicates
#
# entry=input("Enter elements: ")
# numbers=list(map(int, entry.split()))
#
# def findDuplicates(arr):
#
#     track = set()
#     duplicate = set()
#     for a in arr:
#         if a in track:
#             duplicate.add(a)
#         else:
#             track.add(a)
#
#     return duplicate
#
# print(findDuplicates(numbers))

# Group anagrams

# entry=input("Enter words: ")
# words = list(entry.split())

# def groupAnagram(words):
#
#     anagramMap = {}
#
#     for word in words:
#         sortedWord = ''.join(sorted(word))
#
#         if sortedWord not in anagramMap:
#             anagramMap[sortedWord]=[]
#
#         anagramMap[sortedWord].append(word)
#
#     result= []
#     for a in anagramMap.values():
#         result.append(a)
#
#     return result
#
# print(groupAnagram(words))

# #Sum of digits
#
# interger = input()
# sumint = 0
#
# for i in interger:
#     sumint += int(i)
#
# sumint=str(sumint)
#
# if sumint == sumint[::-1]:
#     print("is palindrome")
# else:
#     print("Not palindrome")

# #Implement bubble sort on a list of integers
#
# data=input("Enter numbers")
# numlist=list(map(int,data.split()))
#
# n=len(numlist)
#
# for i in range(n):
#     for j in range(0,n-i-1):
#         if numlist[j]>numlist[j+1]:
#             numlist[j], numlist[j+1] = numlist[j+1], numlist[j]
#
# print(numlist)


# def count_digits(str):
#     count = list()
#     for char in str:
#         if char.isdigit():
#             count.append(char)
#     return len(count), count
#
# entry=input("Eenter the string: ")
# print("Number or digits are:", count_digits(entry))







