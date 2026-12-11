class Solution:
    def convert(self, s: str, numRows: int) -> str:
        # def gp(a,r,n):
        #     return [a*(r**i) for i in range(s)]
        # x=[]
        # i=0
        # n=len(s)
        # y=0
        # while i<n-1:
        #     x.append(s[y])

        if numRows==1 or numRows>=len(s):
            return s

        idx,d=0,1
        rows=['']*numRows

        for char in s:
            rows[idx]+=char
            if idx==0:
                d=1
            elif idx==numRows-1:
                d=-1
            idx+=d
        return ''.join(rows)