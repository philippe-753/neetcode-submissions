class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        R, C = len(grid), len(grid[0])
        max_area = 0

        def dfs(row, col):
            
            grid[row][col] = -1 # change so to no visit again

            ans = 1
            for dr, dc in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
                nr, nc = row + dr, col + dc
                if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1:
                    ans += dfs(nr, nc)
            
            return ans
                
        for row in range(R):
            for col in range(C):
                if grid[row][col] == 1:
                    max_area = max(dfs(row, col), max_area)


        return max_area
