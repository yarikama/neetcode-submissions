class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # p1 = p2 = 0
        # n, m = len(s), len(t)

        # while p1 < n and p2 < m:
        #     if s[p1] == t[p2]:
        #         p1 += 1 
        #     p2 += 1

        # return p1 == n

        n, m = len(s), len(t)

        if m < n:
            return False

        ################################################################################
        # create the table
        cache = [[m + 1] * 26 for _ in range(m)] # index m means the point we couldn't reached
                                                 # initialize it with where couldn't reached
        cache[m-1][ord(t[m - 1]) - ord("a")] = m - 1

        # start from the back
        for i in range(m-2, -1, -1):
            cache[i] = cache[i+1][:] # copy the next row
            cache[i][ord(t[i]) - ord("a")] = i
        
        ################################################################################
        # index jumping
        p1, p2 = 0, 0
        while p1 < n and p2 < m:
            p2 = cache[p2][ord(s[p1]) - ord("a")] + 1
            p1 += 1

        return p1 == n

        

