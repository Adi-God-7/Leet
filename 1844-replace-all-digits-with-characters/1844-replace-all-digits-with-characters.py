class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        c=list(s)
        for i in range(1,len(c),2):
            c[i]=chr(ord(c[i-1])+int(c[i]))
        return "".join(c)