# Last updated: 28/12/2026, 15:42:00
1class Solution(object):
2    def increasingTriplet(self, nums):
3        """
4        :type nums: List[int]
5        :rtype: bool
6        """
7        """left = 0
8        right = len(nums)-1
9        mid= (left+right)//2
10        while right>left:
11            if nums[right]>nums[mid]>nums[left]:
12                return True
13            left+=1
14            right-=1
15        return False
16
17"""
18
19        first = float('inf')
20        second = float('inf')
21
22        for num in nums:
23            if num <= first:
24                # Smallest value so far
25                first = num
26            elif num <= second:
27                # Second smallest value (greater than some earlier first)
28                second = num
29            else:
30                # Found a value greater than both first and second
31                return True
32
33        return False
34                