# 3.Find Duplicate Elements in an Array
# Question: Given an array, find all duplicate elements.
# Hint: Use hash set to track a elements you've already seen.
# Sample Input: [1, 2, 3, 4, 5, 2, 6, 7, 8, 1]
# Sample output: [1, 2]


def findDuplicates(inList):
    newSet = set()
    for i in inList:
        if i in newSet:
            return True
        else:
            newSet.add(i)
    return False


i_list = input("Enter elements for list:")
iList = list(map(int, i_list.split()))

print("Dose list has duplicate elements?", findDuplicates(iList))
