class Solution:
    def arraySign(self, nums: list[int]) -> int:
        prod = 1
        for i in nums:
            prod = prod*i

        def signFunc(x):
            if x>0:
                return 1
            elif x<0:
                return -1
            elif x==0:
                return 0
        return signFunc(prod)

if __name__== "__main__":
    nums = list(map(int, input().split()))

    sol=Solution()
    print(sol.arraySign(nums))
