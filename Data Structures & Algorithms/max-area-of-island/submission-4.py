class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        res = 0
        delta = [[0,1],[0,-1],[1,0],[-1,0]]

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    grid[r][c] = 0
                    cells = [[r,c]]
                    area = 1
                    while cells:

                        curr_cell = cells.pop()
                        row = curr_cell[0]
                        col = curr_cell[1]
                        for i in delta:
                            curr_r = row + i[0]
                            curr_c = col + i[1]

                            if curr_r >= 0 and curr_r < len(grid) and curr_c >= 0 and curr_c < len(grid[0]) and grid[curr_r][curr_c] == 1:
                                cells.append([curr_r, curr_c])
                                grid[curr_r][curr_c] = 0
                                area += 1
                    res = max(res, area)

        return res
