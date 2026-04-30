"""
Medium 10 — Longest Subarray with Sum Zero (or with equal 0/1)

Title: Given array of integers (possibly including negative), find the length of the longest contiguous subarray whose sum is zero.
Outline: Use prefix sums; store first index each prefix sum appears in dict; when you see same prefix again, subarray between indices sums to 0; calculate length.
Complexity: O(n) time, O(n) space.
"""

def longestSubarrSumZero(numbers):
    maxlen = 0
    prefix = 0
    seen = {0:-1}

    for j in range(len(numbers)):
        prefix += numbers[j]

        if prefix in seen:
            i = seen[prefix]
            currLen = j-i
            maxlen = max(maxlen, currLen)
        else:
            seen[prefix]= j

    return maxlen

if __name__ == "__main__":
    nums = list(map(int, input().split()))

    print(f"Length of the longest subarray with sum 0: {longestSubarrSumZero(nums)}")



    