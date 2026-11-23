# Last updated: 23/11/2026, 15:51:00
1class RecentCounter(object):
2
3    def __init__(self):
4        self.recent_counter = collections.deque()
5        
6
7    def ping(self, t):
8        self.recent_counter.append(t)
9        while (self.recent_counter[0] < t - 3000):
10            self.recent_counter.popleft()
11        return len(self.recent_counter)
12        """
13        :type t: int
14        :rtype: int
15        """
16        
17
18
19# Your RecentCounter object will be instantiated and called as such:
20# obj = RecentCounter()
21# param_1 = obj.ping(t)