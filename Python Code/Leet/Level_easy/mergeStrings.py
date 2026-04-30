class Solution(): 
    def mergeAlternately(self, word1: str, word2: str)-> str: 
        merged = []
        max_range = max(len(word1), len(word2))

        for i in range(max_range):
            if i < len(word1):
                merged.append(word1[i])
            if i < len(word2):
                merged.append(word2[i])
        return ''.join(merged)

if __name__ == "__main__":
    word1 = input().lower()
    word2 = input().lower()

    sol = Solution()
    print(sol.mergeAlternately(word1,word2))