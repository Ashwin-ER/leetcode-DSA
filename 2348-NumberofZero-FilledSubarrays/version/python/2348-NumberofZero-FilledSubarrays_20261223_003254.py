# Last updated: 23/12/2026, 00:32:54
1class Solution(object):
2    def zeroFilledSubarray(self, nums):
3        """
4        :type nums: List[int]
5        :rtype: int
6        """ 
7        cons_zero_cnt = 0
8        count = 0 
9        for num in nums:
10            if num == 0:
11                cons_zero_cnt = cons_zero_cnt + 1
12            else:
13                cons_zero_cnt = 0
14            count = count + cons_zero_cnt
15        return count
16            