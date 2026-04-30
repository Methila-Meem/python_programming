class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        sarr = sorted(arr)
        if len(sarr)<=2:
            return True
        diff = sarr[1]-sarr[0]
        for i in range(2, len(sarr)):
            if sarr[i]-sarr[i-1] != diff:
                return False
        return True
            
if __name__=='__main__':
    arr = list(map(int, input().split()))
    sol = Solution()
    print(sol.canMakeArithmeticProgression(arr))

    # done


if __name__=='__main__':
    arr = list(map(int, input().split()))
    sol = Solution()
    print(sol.canMakeArithmeticProgression(arr))