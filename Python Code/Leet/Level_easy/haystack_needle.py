class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        
        indecies = []

        for i in range(len(haystack)):
            if haystack.startswith(needle, i):
                return i
        return 0 if needle == "" else -1
        
if __name__ =="__main__":
    haystack= input().lower()
    needle= input().lower()

    sol = Solution()
    print(sol.strStr(haystack, needle))
