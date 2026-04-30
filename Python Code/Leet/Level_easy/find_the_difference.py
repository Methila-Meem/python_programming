class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        char_counter = dict()
        extra = []

        for ch in s:
            char_counter[ch] = char_counter.get(ch, 0) +1

        for ch in t:
            if ch not in char_counter:
                extra.append(ch)
            elif char_counter[ch]==0:
                extra.append(ch)
            else:
                char_counter[ch]-=1
        return ''.join(extra)
            
if __name__ == "__main__":
    s = input()
    t = input()
    sol = Solution()

    print(sol.findTheDifference(s, t))
