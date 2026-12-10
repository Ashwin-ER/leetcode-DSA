# Last updated: 10/12/2026, 12:23:04
1class Solution(object):
2    def minEatingSpeed(self, piles, h):
3        l, r = 1, max(piles)
4        res = r
5
6        while l <= r:
7            k = (l + r) // 2
8            hours = 0
9
10            for p in piles:
11                hours += (p + k - 1) // k
12
13            if hours <= h:
14                res = k
15                r = k - 1
16            else:
17                l = k + 1
18
19        return res