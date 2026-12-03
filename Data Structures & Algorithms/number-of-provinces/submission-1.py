class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        visited = [False] * n
        provinces = 0

        for start in range(n):                 # try every city as a starting point
            if visited[start]:
                continue                       # already part of a province we counted
            provinces += 1                     # new unvisited city = new province
            visited[start] = True
            stack = [start]
            while stack:
                city = stack.pop()
                for other in range(n):
                    if isConnected[city][other] == 1 and not visited[other]:
                        visited[other] = True  # mark when you add it to the stack
                        stack.append(other)
        return provinces