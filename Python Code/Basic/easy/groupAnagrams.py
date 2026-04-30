"""
 Group Anagrams

Title: Given list of strings strs, group anagrams together.
Outline: Key = sorted string or char-count tuple; use defaultdict(list).
Complexity: O(n * m log m) with sorting, or O(n*m) using counts where m = avg length.
"""

from collections import defaultdict
def group_anagrams(strings):
    # groupMap = defaultdict(list)
    groupMap = {}
    
    for str in strings:
        sortedstr = ''.join(sorted(str)) 

        if sortedstr not in groupMap:
            groupMap[sortedstr] = []
        groupMap[sortedstr].append(str)
    return groupMap

if __name__ == "__main__":
    strs= list(input().split())

    print(f"Anagram groups are: {group_anagrams(strs)}")


        