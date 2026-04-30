class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            if flowerbed[i]==0 and (i==0 or flowerbed[i-1]==0) and (i== len(flowerbed)-1 or flowerbed[i+1]==0):
                flowerbed[i]=1
                n -=1
        
        if n<=0:
            return True
        else:
            return False
        
if __name__ == "__main__":
    fb=list(map(int, input("Enter flowerbad pattern: ").split()))
    n=int(input("New flower number: "))

    sol = Solution()
    print(sol.canPlaceFlowers(fb, n))