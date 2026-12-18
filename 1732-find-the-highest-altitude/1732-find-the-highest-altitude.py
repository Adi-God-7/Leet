class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        alt=[0]
        s=0
        mx=0
        for i in range(len(gain)):
            s+=gain[i]
            alt.append(s)
            mx=max(alt)
        return mx