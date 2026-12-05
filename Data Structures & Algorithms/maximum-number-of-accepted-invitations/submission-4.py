class Solution:
    def maximumInvitations(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        # no girl has any match rn
        UNMATCH = -1
        match = [UNMATCH] * n

        # match for the boy
        def dfs(boy: int, visited: set[int]) -> bool:
            for girl in range(n):
                # already visited
                if girl in visited:
                    continue

                # impossible to have a match
                if grid[boy][girl] == 0:
                    continue

                # mark it
                visited.add(girl)

                # if the girl's not been matched or see the previous matcher with the girl can yield
                if match[girl] == -1 or dfs(match[girl], visited):
                    match[girl] = boy
                    return True

            return False

        # see how many boys can successfully get match
        return sum(dfs(boy, set()) for boy in range(m))