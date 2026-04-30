"""
Count occurrences

Title: Given a list nums, return a dict mapping each number to its frequency.
Why: basic counting.
Hint / Outline: Use Counter(nums) or defaultdict(int) & loop.
Complexity: O(n) time, O(n) space.
"""
def count_occurrences(nums):
    counter = {}
    for n in nums:
        if n not in counter:
            counter[n] = counter.get(n, 0)+1
        else:
            counter[n] +=1
    return counter

if __name__ == "__main__": 
    nums=list(map(int, input().split()))
    print(f"The frequencies of each number are: {count_occurrences(nums)}")

