class Solution:
    def minCost(self, colors: str, neededTime: list[int]) -> int:
        tcount = 0
        for i in range(1, len(colors)):
            if colors[i] ==colors[i-1]:
                tcount +=min(neededTime[i], neededTime[i-1])
        return tcount
        
if __name__ == "__main__":
    colors = input().strip()
    needTime=list(map(int, input().split()))
    sol = Solution()

    print(sol.minCost(colors, needTime))