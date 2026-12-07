# Last updated: 08/12/2026, 00:48:26
1class Solution(object):
2    def search(self, nums, target):
3        left = 0
4        right = len(nums)-1
5
6        while right >= left:
7            mid = (right + left)//2
8
9            if nums[mid]==target:
10                return mid
11            elif nums[mid] < target:
12                left = mid +1
13            else:
14                right = mid - 1
15        return -1
16
17
18