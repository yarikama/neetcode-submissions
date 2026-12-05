class Solution:
    def maximumInvitations(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        UNMATCH = -1
        # no girl has any match rn
        match = [UNMATCH] * n

        def dfs(boy: int, visited: set[int]) -> bool:
            for girl in range(n):
                if girl in visited:
                    continue

                if grid[boy][girl] == 0:
                    continue

                visited.add(girl)

                if match[girl] == -1 or dfs(match[girl], visited):
                    match[girl] = boy
                    return True

            return False

        return sum(dfs(boy, set()) for boy in range(m))