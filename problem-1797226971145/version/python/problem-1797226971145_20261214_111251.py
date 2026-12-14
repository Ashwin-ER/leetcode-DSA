# Last updated: 14/12/2026, 11:12:51
1class Solution:
2    def smallestDivisor(self, nums, threshold):
3
4        # Minimum and maximum possible divisors
5        left = 1
6        right = max(nums)
7
8        def can_divide(divisor):
9
10            total = 0
11
12            for num in nums:
13
14                # Ceiling division
15                total += (num + divisor - 1) // divisor
16
17                # Early exit if threshold is exceeded
18                if total > threshold:
19                    return False
20
21            return True
22
23        # Binary Search
24        while left < right:
25
26            mid = (left + right) // 2
27
28            if can_divide(mid):
29
30                # Divisor works; try a smaller one
31                right = mid
32
33            else:
34
35                # Divisor is too small
36                left = mid + 1
37
38        return left