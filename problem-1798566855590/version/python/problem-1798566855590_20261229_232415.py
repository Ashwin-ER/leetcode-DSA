# Last updated: 29/12/2026, 23:24:15
1class Solution(object):
2    def majorityElement(self, nums):
3        """
4        :type nums: List[int]
5        :rtype: int
6        """
7        count = {}
8
9        for num in nums:
10            if num not in count:
11                count[num] = 1
12            else:
13                count[num]+=1
14            if count[num]>len(nums)//2:
15                return num
16
17
18        