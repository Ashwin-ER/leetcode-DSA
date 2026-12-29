# Last updated: 29/12/2026, 23:27:54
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
14            """if count[num]>len(nums)//2:
15                return num"""
16        for key, value in count.items():
17            if value>len(nums)//2:
18                return key
19
20
21
22        