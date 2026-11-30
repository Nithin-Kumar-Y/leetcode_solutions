class Solution(object):
    def removeOuterParentheses(self, s):
        """
        :type s: str
        :rtype: str
        """
        n=len(s)
        val=0
        prefixsum=[0]*(n+1)
        for i in range(1, n+1):
            if s[i-1]=="(":
                val+=1
            else:
                val-=1
            prefixsum[i]=val
        l=0
        ans=""
        for r in range(1, n+1):
            if prefixsum[r]==0:
                ans+=s[l+1:r-1]
                l=r
        return ans