class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        seen= set()
        for i in bulbs:
            if i in seen:
                seen.remove(i)
            else:
                seen.add(i)
        seen = list(seen)
        seen.sort()
        return seen