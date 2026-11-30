class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """
        n=len(s)
        best=0
        curr=0
        for r in range(n):
            ch = s[r]
            if ch=="(":
                curr+=1
                if curr>best:
                    best=curr
            elif ch==")":
                curr-=1
        return best