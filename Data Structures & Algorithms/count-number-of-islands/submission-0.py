class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        visited = set()

        rows = len(grid)
        cols = len(grid[0])

        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        # go through each direction and add any land from any direction to visited so that the island is not double counted
        def dfs(r, c):

            if r < 0 or c < 0 or r >= rows or c >= cols or (r, c) in visited or grid[r][c] == "0":
                return
            
            visited.add((r, c))


            for dr, dc in directions:
                dfs(dr + r, dc + c)
        
        count = 0

        # go through each block in grid and if any are land and have not been added to visited count as its own island and call dfs to add surrounding land to seen
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    dfs(r, c)
                    count += 1

        return count
        

        