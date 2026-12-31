class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        adj_list=[[] for _ in range(len(edges)+2)]

        for u,v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)

        for i in range(1,len(adj_list)):
            if len(adj_list[i])==len(edges):
                return i

        return -1