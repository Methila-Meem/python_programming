class Solution:

    def gcd(self,a,b):
        while b!=0:
            temp = b
            b = a%b
            a = temp
        return a
    
    def gcdOfStrings(self, str1: str, str2: str) -> str:

        n1 = len(str1)
        n2 = len(str2)

        if str1+str2 !=str2+str1:
            return ""
        
        gcd_len = self.gcd(n1, n2)
        prefix = str1[:gcd_len]

        return prefix


if __name__ == "__main__":
    s1=input("Enter first string:")
    s2=input("Enter second string:")

    sol = Solution()
    print(sol.gcdOfStrings(s1, s2))