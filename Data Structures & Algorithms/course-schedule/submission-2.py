class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for a, b in prerequisites:
            graph[b].append(a)

        state = [0] * numCourses  # 0 = unvisited, 1 = on current path, 2 = done

        def has_cycle(course):
            if state[course] == 1:
                return True
            if state[course] == 2:
                return False
            state[course] = 1
            for nxt in graph[course]:
                if has_cycle(nxt):
                    return True
            state[course] = 2
            return False

        for c in range(numCourses):
            if has_cycle(c):
                return False
        return True