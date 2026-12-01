class Solution:
    def buildMatrix(
        self, 
        k: int, 
        rowConditions: List[List[int]], 
        colConditions: List[List[int]]
    ) -> List[List[int]]:
        r_res = self.topo_sort(k, rowConditions)
        if not r_res:
            return []

        c_res = self.topo_sort(k, colConditions)
        if not c_res:
            return []

        res = [[] for _ in range(k+1)]

        for i, num in enumerate(r_res):
            res[num].append(i)

        for i, num in enumerate(c_res):
            res[num].append(i)

        ans = [[0] * k for _ in range(k)]
        for i in range(1, k+1):
            r, c = res[i]
            ans[r][c] = i

        return ans
        
    
    def topo_sort(
        self,
        k: int,
        l: List[List[int]],
    ):
        # adj = [[] for _ in range(k+1)]
        # for fro, to in l:
        #     adj[fro].append(to)

        # output = []
        # visited, cycle = set(), set()
        
        # def dfs(src) -> bool:
        #     if src in cycle:
        #         return False

        #     if src in visited:
        #         return True

        #     cycle.add(src)
        #     for nei in adj[src]:
        #         if not dfs(nei):
        #             return False

        #     cycle.remove(src)
        #     visited.add(src)
        #     output.append(src)
        #     return True

        # for i in range(1, k+1):
        #     if not dfs(i):
        #         return []

        # return output[::-1]

        adj = [[] for _ in range(k+1)]
        indegree = [0] * (k + 1)

        for fro, to in l:
            adj[fro].append(to)
            indegree[to] += 1

        output = []

        q = deque(
            [i for i in range(1, k+1) if indegree[i] == 0]
        )

        while q:
            curr = q.popleft()
            output.append(curr)

            for nei in adj[curr]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)

        return output if len(output) == k else []


