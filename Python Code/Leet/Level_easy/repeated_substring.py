class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:

        w = len(s) #taking word length
        if w<=1:
            return False
        
        for l in range (1, w//2+1):
            if w%l==0:
                sub = s[:l]
                if sub*(w//l)==s:
                    return True
        return False
        
if __name__ == "__main__":
    s = input()
    sol = Solution()

    print(sol.repeatedSubstringPattern(s))