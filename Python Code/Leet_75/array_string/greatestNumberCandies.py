class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candy = max(candies)
        result = []

        for kid in candies:
            if kid+extraCandies > max_candy:
                result.append(True)
            else:
                result.append(False)

        return result
    
if __name__ == "__main__":
    candies=list(map(int, input("Enter the number of candies:").split()))
    extra=int(input("Enter extra candies:"))

    sol = Solution()
    print(sol.kidsWithCandies(candies, extra))