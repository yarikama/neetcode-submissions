class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        p1 = p2 = 0
        n, m = len(s), len(t)

        while p1 < n and p2 < m:
            if s[p1] == t[p2]:
                p1 += 1 
            p2 += 1

        print(p1, p2)

        return True if p1 == n else False
    