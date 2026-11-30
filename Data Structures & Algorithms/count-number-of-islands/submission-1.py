class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # naive solution, look at every adjacent node for every 1 - inefficient
        # what jumps out first is maybe using an empty matrix to track the current island number and use a recurrence to see how large that island is
        # e.g. i found my first island, lets use 1 and mark the other parts of that island, once the recurrence returns, lets find the next island and repeat
        visited = [[0 for _ in range(len(grid[0]))] for _ in range(len(grid))]
        islands = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and visited[i][j] == 0:
                    islands += 1
                    to_search = [[i,j]]
                    visited[i][j] = 1
                    while to_search:
                        cell = to_search.pop()
                        row = cell[0]
                        col = cell[1]

                        left = row - 1
                        right = row + 1
                        up = col - 1
                        down = col + 1

                        if self.validCell(grid, visited, left, col):
                            to_search.append([left, col])
                            visited[left][col] = 1
                        if self.validCell(grid, visited, right, col):
                            to_search.append([right, col])
                            visited[right][col] = 1
                        if self.validCell(grid, visited, row, up):
                            to_search.append([row, up])
                            visited[row][up] = 1
                        if self.validCell(grid, visited, row, down):
                            to_search.append([row, down])
                            visited[row][down] = 1
        
        return islands
    
    def validCell(self, grid: List[List[str]], visited: List[List[int]], row: int, col: int) -> bool:
        return row >= 0 and row < len(visited) and col >= 0 and col < len(visited[0]) and grid[row][col] != "0" and visited[row][col] == 0
