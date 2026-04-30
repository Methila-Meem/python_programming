"""
Two Sum (indices)

Title: Given nums and target, return indices of two numbers that add up to target (one solution guaranteed).
Outline: Use a dict mapping value → index, check complement for each element. (See template #2.)
Complexity: O(n) time, O(n) space.
"""

def two_sum(nums, target):
    mapin = {}
    pairs = []

    for i, num in enumerate(nums):
        complement = target - num
        if complement in mapin:
            # for prev_index in mapin[complement]:
            #     pairs.append([prev_index, i])
            return [mapin[complement], i]
        mapin[num]=i
    #     if num not in mapin:
    #         mapin[num] = []
    #     mapin[num].append(i)
    # return pairs

if __name__ == "__main__": 
    nums=list(map(int, input().split()))
    target = int(input())
    print(f"The indices of target sum of the two numbers are: {two_sum(nums, target)}")