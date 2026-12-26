class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res=[]
        for i in bulbs:
            if i not in res:
                res.append(i)
            else:
                res.remove(i)
        res.sort()
        return res