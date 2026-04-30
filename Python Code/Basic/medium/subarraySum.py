"""
Subarray Sum Equals K (count subarrays)

**Title:** Count number of contiguous subarrays that sum to `k`.

**Outline:** Use prefix sum frequency map: increment answer by `seen[prefix - k]` as you iterate, update `seen[prefix]`. (See template #4.)

**Complexity:** O(n) time, O(n) space.
"""
def subarray_sum(nums, k):

    prefix_sum=0
    counter = 0
    seen = {0:1}
    
    for num in nums:

        prefix_sum+=num
        need = prefix_sum-k

        if need in seen:
                counter +=seen[need]
        seen[prefix_sum] = seen.get(prefix_sum, 0) + 1
    return counter

if __name__ == "__main__":

    nums = list(map(int, input().split()))
    k = int(input())

    print(f"Number of subarry found: {subarray_sum(nums, k)}")

        
