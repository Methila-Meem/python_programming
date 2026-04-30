class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        char_counter = {}

        for c in s:
            char_counter[c] = char_counter.get(c, 0) + 1

        for c in t:
            if c in char_counter:
                char_counter[c] -=1
            else:
                return False
            
            if char_counter[c]<0:
                return False

        for count in char_counter.values():
            if count !=0:
                return False
        return True
    
if __name__ == "__main__":
    s = input()
    t = input()
    sol = Solution()

    print(sol.isAnagram(s, t))