# Last updated: 13/12/2026, 12:33:15
1class Solution:
2    def minDays(self, bloomDay, m, k):
3
4        # Not enough flowers to make the bouquets
5        if m * k > len(bloomDay):
6            return -1
7
8        # Minimum and maximum possible days
9        left = min(bloomDay)
10        right = max(bloomDay)
11
12        def can_make(day):
13
14            bouquets = 0
15            consecutive = 0
16
17            for bloom in bloomDay:
18
19                if bloom <= day:
20
21                    consecutive += 1
22
23                    if consecutive == k:
24                        bouquets += 1
25                        consecutive = 0
26
27                else:
28                    consecutive = 0
29
30            return bouquets >= m
31
32        # Binary Search
33        while left < right:
34
35            mid = (left + right) // 2
36
37            if can_make(mid):
38
39                # This day works; search earlier days
40                right = mid
41
42            else:
43
44                # Need more time for flowers to bloom
45                left = mid + 1
46
47        return left