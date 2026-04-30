"""
Medium 9 — Group Shifted Strings (variant)

Title: Strings that are shifted versions of each other (each char shifted by same offset). Group them.
Outline: Normalize each word by mapping to differences between consecutive characters modulo 26 → tuple key. Use defaultdict(list).
Complexity: O(n * m), m = avg word length.
"""
from collections import defaultdict

def normalize(w):
    if len(w) <= 1:
        return ()
    
    diffs = []
    for i in range(1,len(w)):
        prevW = ord(w[i-1])
        currW = ord(w[i])

        diff = (currW-prevW)%26
        diffs.append(diff)

    return tuple(diffs)

def shiftedStringGroups(words):
    groups = defaultdict(list)

    for word in words:
        key = normalize(word)
        groups[key].append(word)

    #return dict(groups)
    return list(groups.values())

if __name__=="__main__":
    words = list(input().split())

    print(f"Grouped strings: {shiftedStringGroups(words)}")