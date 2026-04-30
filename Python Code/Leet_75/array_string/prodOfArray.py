class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        ans = []
        n = len(nums)
        pre = 1

        for i in range(n):
            ans.append(pre)
            pre = pre*nums[i]
        
        suf = 1

        for i in range(n-1,-1,-1):
            ans[i] = ans[i]*suf
            suf = suf*nums[i]

        return ans

if __name__== '__main__':
    nums = list(map(int, input("Enter the numbers: ").split()))
    sol = Solution()

    print("Products of numbers except self: ", sol.productExceptSelf(nums))