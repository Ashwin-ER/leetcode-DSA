# Last updated: 09/12/2026, 00:00:40
1class Solution(object):
2    def searchInsert(self, nums, target):
3        left = 0
4        right = len(nums) - 1
5
6        while left <= right:
7
8            mid = (left + right) // 2
9
10            if nums[mid] == target:
11                return mid
12
13            elif nums[mid] < target:
14                left = mid + 1
15
16            else:
17                right = mid - 1
18
19        return left
20            
21