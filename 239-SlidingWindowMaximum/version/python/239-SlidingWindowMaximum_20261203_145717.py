# Last updated: 03/12/2026, 14:57:17
1class Solution(object):
2    def maxSlidingWindow(self, nums, k):
3        """
4        :type nums: List[int]
5        :type k: int
6        :rtype: List[int]
7        """
8        res = []
9        window = deque()
10
11        for i, num in enumerate(nums):
12            while window and window[0] < i-k+1:
13                window.popleft()
14            while window and nums[window[-1]] < num:
15                window.pop()
16
17            window.append(i)
18
19            if i>=k-1:
20                res. append(nums [window[0]])
21        return res
22
23            
24