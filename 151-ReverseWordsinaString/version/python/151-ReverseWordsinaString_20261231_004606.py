# Last updated: 31/12/2026, 00:46:06
1class Solution(object):
2    def reverseWords(self, s):
3    #    """ left = 0 
4    #     right = len(s)-1
5    #     s=list(s)
6        
7    #     while right> left:
8    #         s[left], s[right] = s[right], s[left]
9    #         left+=1
10    #         right-=1
11    #     s.reverse()
12    #     return "".join(s)
13    #     """
14        words = s.split()
15        words.reverse()
16        return " ".join(words)
17