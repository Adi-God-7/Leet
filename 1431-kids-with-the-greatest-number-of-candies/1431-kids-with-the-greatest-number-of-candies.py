class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        n=len(candies)
        res=[]
        mx=max(candies)
        for i in range(n):
            if(candies[i]+extraCandies>=mx):
                res.append(True)
            else:
                res.append(False)
        return res