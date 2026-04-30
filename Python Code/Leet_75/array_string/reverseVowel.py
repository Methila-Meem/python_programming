class Solution:
    def reverseVowels(self, s: str) -> str:
        # vowels = []
        # index = []

        # for i in range(nlen(s)):
        #     if s[i].lower() in 'aeiou':
        #         vowels.append(s[i])
        #         index.append(i)
        
        # reversed_vowels = vowels[::-1]
        # s = list(s)
        # j = 0

        # for i in index:
        #     s[i]=reversed_vowels[j]
        #     j+=1

        s = list(s)
        left = 0
        right = len(s)-1
        vowels ='aeiouAEIOU'

        while left < right:

            if left<right and s[left] not in vowels:
                left +=1
            if left<right and s[right] not in vowels:
                right -=1
            else:
                s[left], s[right] = s[right], s[left]
                left +=1
                right-=1

        return ''.join(s)
    
if __name__== '__main__':
    s = input("Enter the string: ")
    sol = Solution()

    print("After reversing: ", sol.reverseVowels(s))