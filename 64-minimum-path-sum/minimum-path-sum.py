from typing import List

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        cols = len(grid[0])
        dp = [float('inf')] * cols
        dp[0] = 0

        for row in grid:
            dp[0] += row[0]
            for j in range(1, cols):
                dp[j] = row[j] + min(dp[j], dp[j - 1])

        return dp[-1]