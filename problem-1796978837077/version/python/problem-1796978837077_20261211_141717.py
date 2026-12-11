# Last updated: 11/12/2026, 14:17:17
1
2class Solution:
3    def shipWithinDays(self, weights, days):
4
5        left = max(weights)
6        right = sum(weights)
7
8        while left < right:
9
10            mid = (left + right) // 2
11
12            days_needed = 1
13            current_load = 0
14
15            for weight in weights:
16
17                if current_load + weight <= mid:
18                    current_load += weight
19
20                else:
21                    days_needed += 1
22                    current_load = weight
23
24            if days_needed <= days:
25                right = mid
26
27            else:
28                left = mid + 1
29
30        return left
31