"""
Medium 7 — Longest Substring with At Most K Distinct Characters

Title: Return length of longest substring that contains at most k distinct characters.
Outline: Sliding window + counts dict; shrink when distinct > k. (See template #5.)
Complexity: O(n) time.
"""

def longestSubstring_kDistinct(string, k):
    start = 0
    maxlen = 0
    count = {}
    n = len(string)

    for i in range(n):
        sub = string[i]
        count[sub] = count.get(sub, 0)+1

        while len(count)>k:
            leftChar = string[start]
            count[leftChar] -=1

            if count[leftChar] ==0:
                count.pop(leftChar)
            start +=1

        currentlen = i-start+1
        maxlen = max(currentlen, maxlen)
  
    return maxlen


if __name__== "__main__":
    str = input("Eenter the substring: ")
    k = int(input("Eenter the k value: "))

    print(f"The length of longest substring with k distinct characters: {longestSubstring_kDistinct(str, k)}")
