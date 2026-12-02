class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        if len(pairs)==0:
            return s
        n = len(s)
        parent = [i for i in range(n)]

        # Find the root of a component
        def find(x):
            if parent[x] == x:
                return x

            parent[x] = find(parent[x])
            return parent[x]

        # Connect two components
        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a != root_b:
                parent[root_a] = root_b

        # Step 1: Connect indices using the given pairs
        for a, b in pairs:
            union(a, b)

        # Step 2: Group characters by connected component
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Step 3: Sort characters in each component
        for root in groups:
            groups[root].sort(reverse=True)

        # Step 4: Build the smallest string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
