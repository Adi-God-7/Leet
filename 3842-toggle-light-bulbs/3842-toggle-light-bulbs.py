class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        on=set()
        for x in bulbs:
            if x in on:
                on.remove(x)
            else:
                on.add(x)
        return sorted(on)
