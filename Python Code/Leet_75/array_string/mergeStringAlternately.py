class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n1 = len(word1)
        n2 = len(word2)

        # merged = ""

        # if n1==n2:
        #     for i in range(n1):
        #         merged += word1[i] 
        #         merged += word2[i] 

        # if n1<n2:
        #     for i in range(n1):
        #         merged += word1[i] 
        #         merged += word2[i] 
        #     merged += word2[n1:]
        
        # if n1>n2:
        #     for i in range(n2):
        #         merged += word1[i] 
        #         merged += word2[i] 
        #     merged += word1[n2:]

        merged = []
        max_len = max(n1,n2)

        for i in range(max_len):
            if i < n1:
                merged.append(word1[i])
            if i < n2:
                merged.append(word1[i])

        return ''.join(merged)


if __name__ == "__main__":
    word1=input("Enter first word:")
    word2=input("Enter second word:")

    sol = Solution()
    print(sol.mergeAlternately(word1, word2))