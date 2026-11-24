# Last updated: 24/11/2026, 19:01:54
1class MyQueue(object):
2
3    def __init__(self):
4        self.s1=[]
5        self.s2=[]
6        
7
8    def push(self, x):
9        while self.s1:
10            self.s2.append(self.s1.pop())
11        
12        self.s1.append(x)
13
14        while self.s2:
15            self.s1.append(self.s2.pop())
16        
17
18    def pop(self):
19        return self.s1.pop()
20        
21
22    def peek(self):
23        return self.s1[-1]
24        
25
26    def empty(self):
27        """
28        :rtype: bool
29        """
30        return not self.s1
31        
32
33
34# Your MyQueue object will be instantiated and called as such:
35# obj = MyQueue()
36# obj.push(x)
37# param_2 = obj.pop()
38# param_3 = obj.peek()
39# param_4 = obj.empty()