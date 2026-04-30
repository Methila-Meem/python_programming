class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        number = int("".join(map(str, digits)))
        number = number+1
        new_digit = [int(n) for n in str(number)]
        return new_digit

        
if __name__=='__main__':
    digits = list(map(int, input().split()))

    sol = Solution()
    print(sol.plusOne(digits))