class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        seen = False
        for d in "9876543210":
            if d in s:
                if seen:
                    return int(d)
                seen = True
        return -1