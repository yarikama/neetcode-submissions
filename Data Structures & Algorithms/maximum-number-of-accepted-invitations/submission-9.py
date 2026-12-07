from collections import deque
from typing import List

class Solution:
    def maximumInvitations(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        UNMATCH = -1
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




        # # # # # # # # # # # # # # # # # # # # # 
        # Hungarian # # # # # # # # # # # # # # # 
        # # # # # # # # # # # # # # # # # # # # # 
        # m, n = len(grid), len(grid[0])

        # # no girl has any match rn
        # UNMATCH = -1
        # match = [UNMATCH] * n

        # # match for the boy
        # def dfs(boy: int, visited: set[int]) -> bool:
        #     for girl in range(n):
        #         # already visited
        #         if girl in visited:
        #             continue

        #         # impossible to have a match
        #         if grid[boy][girl] == 0:
        #             continue

        #         # mark it
        #         visited.add(girl)

        #         # if the girl's not been matched or see the previous matcher with the girl can yield
        #         if match[girl] == -1 or dfs(match[girl], visited):
        #             match[girl] = boy
        #             return True

        #     return False

        # # see how many boys can successfully get match
        # return sum(dfs(boy, set()) for boy in range(m))


        # # # # # # # # # # # # # # # # # # # # # 
        # Edmonds Karp  # # # # # # # # # # # # #  
        # # # # # # # # # # # # # # # # # # # # # 

        # # init
        # m, n = len(grid), len(grid[0])

        # # source, target, number of nodes
        # S, T, N = 0, m + n + 1, m + n + 2 #(nodes with source and target)

        # # init graph and cap
        # adj = [[] for _ in range(N)]
        # cap = [[0] * N for _ in range(N)]

        # def add_edge(u: int, v: int, c: int) -> None:
        #     adj[u].append(v)
        #     adj[v].append(u) # BFS return
        #     cap[u][v] = c

        # for i in range(m):
        #     add_edge(S, 1 + i, 1)
        # for j in range(n):
        #     add_edge(1 + m + j, T, 1)

        # for i in range(m):
        #     for j in range(n):
        #         if grid[i][j] == 1:
        #             add_edge(1 + i, 1 + m + j, 1)

 
        # # Edmonds Karp (BFS to find shortest augmented path)
        # max_flow = 0
        # while True:

        #     # try to find augmenting path
        #     parent = [-1] * N # all orphans initially except source
        #     parent[S] = S
        #     q = deque([S])
        #     while q and parent[T] == -1:
        #         u = q.popleft()
        #         for v in adj[u]:
        #             if parent[v] == -1 and cap[u][v] > 0:
        #                 parent[v] = u

        #                 if v == T:
        #                     break

        #                 q.append(v)

        #     # no valid path -> break
        #     if parent[T] == -1:
        #         break

        #     # find bottle neck
        #     bottleneck = float("inf")
        #     v = T
        #     while v != S:
        #         u = parent[v]
        #         bottleneck = min(bottleneck, cap[u][v])
        #         v = u
            
        #     # deduct the cap
        #     v = T
        #     while v != S:
        #         u = parent[v]
        #         cap[u][v] -= bottleneck
        #         cap[v][u] += bottleneck
        #         v = u

        #     # add the max_flow
        #     max_flow += bottleneck

        # return max_flow






        





































