class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = float('inf')
        second = float('inf')

        for n in nums:
            if n <= first:
                first = n
            elif n<= second:
                second = n
            else:
                return True       
        return False



if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers: ").split()))

    sol = Solution()
    print(sol.increasingTriplet(nums))