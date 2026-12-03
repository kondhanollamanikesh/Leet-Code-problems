class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        next_group_id = m

        group = group.copy()

        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        # Step 2: Store items belonging to each group
        groups = [[] for _ in range(next_group_id)]

        for item in range(n):
            groups[group[item]].append(item)

        # Step 3: Create item and group adjacency lists
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(next_group_id)]

        item_indegree = [0] * n
        group_indegree = [0] * next_group_id

        for curr in range(n):
            for prev in beforeItems[curr]:

                # Item dependency: prev -> curr
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                # Group dependency, only if groups differ
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Step 4: Topological sort of items
        def topo_sort(graph, indegree):

            queue = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            res = []

            while queue:
                node = queue.popleft()
                res.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(res) != len(indegree):
                return []

            return res

        item_order = topo_sort(item_graph, item_indegree)

        if not item_order:
            return []

        # Step 5: Topological sort of groups
        group_order = topo_sort(group_graph, group_indegree)

        if not group_order:
            return []

        # Step 6: Arrange items according to their group order
        sorted_groups = [[] for _ in range(next_group_id)]

        for item in item_order:
            sorted_groups[group[item]].append(item)

        res = []

        for grp in group_order:
            res.extend(sorted_groups[grp])

        return res
