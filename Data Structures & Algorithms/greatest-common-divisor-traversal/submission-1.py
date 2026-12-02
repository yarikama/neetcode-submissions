import math

class UF:

    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [0] * n
        self.count = n

    def find(self, x):
        p = self.par[x]
        while p != self.par[p]:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        return p

    def union(self, x, y) -> bool:
        px, py = self.find(x), self.find(y)
        if px == py:
            return True

        self.count -= 1
        if self.rank[px] < self.rank[py]:
            self.par[px] = py
        elif self.rank[px] > self.rank[py]:
            self.par[py] = px
        else:
            self.par[py] = px
            self.rank[px] += 1

        return False


class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        n = len(nums)
        if n == 1:
            return True

        uf = UF(n)
        factor_first_appear = {}

        for i, num in enumerate(nums):
            if num == 1:
                return False

            # for j in range(2, int(math.sqrt(num))+1):
            #     if num % j == 0:
            #         if j in factor_first_appear:
            #             uf.union(i, factor_first_appear[j])
            #         else:
            #             factor_first_appear[j] = i

            f = 2
            while f * f <= num:
                if num % f != 0:
                    f += 1
                    continue

                if f in factor_first_appear:
                    uf.union(i, factor_first_appear[f])
                else:
                    factor_first_appear[f] = i
                while num % f == 0:
                    num //= f
                
                f += 1

            if num > 1:
                if num in factor_first_appear:
                    uf.union(i, factor_first_appear[num])
                else:
                    factor_first_appear[num] = i

        return uf.count == 1
        













        