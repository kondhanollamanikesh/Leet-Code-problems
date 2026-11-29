class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent=[i for i in range(n)]
        rank=[0]*n
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]
        def union(x,y):
            px=find(x)
            py=find(y)
            if px==py:
                return 
            if rank[px]<rank[py]:
                parent[px]=py
            elif rank[px]>rank[py]:
                parent[py]=px
            else:
                parent[px]=py
                rank[py]+=1
        ans=[]
        for u,v in requests:
            pu=find(u)
            pv=find(v)
            if pu == pv:
                ans.append(True)
                continue
            valid=True
            for x,y in restrictions:
                px=find(x)
                py=find(y)
                if (px==pv and py==pu) or (px==pu and py==pv):
                    valid=False
                    break
            if valid:
                union(u,v)
                ans.append(True)
            else:
                ans.append(False)
        return ans
            