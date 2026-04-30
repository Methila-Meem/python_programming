class Solution:
    def reverseWords(self, s: str) -> str:

        s = s.split()
        reversed = s[::-1]

        return ' '.join(reversed)


if __name__== '__main__':
    sentence = input("Enter the string: ")
    sol = Solution()

    print("After reversing: ", sol.reverseWords(sentence))