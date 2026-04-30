class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        k=len(nums)
        j=0
        for i in range(k):
            if nums[i]!=0:
                nums[j], nums[i] = nums[i], nums[j]
                j+=1
        return nums
        
if __name__ == "__main__":
    nums = list(map(int, input().split()))

    sol = Solution()
    print(sol.moveZeroes(nums))