class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        in_degree = defaultdict(int)
        adj = defaultdict(list)

        for u, v in prerequisites:
            in_degree[u] += 1
            adj[v].append(u)
            in_degree[v] = in_degree[v] if in_degree[v] else 0

        queue = deque()

        for key, value in in_degree.items():
            if value == 0:
                queue.append(key)

        while queue:
            node = queue.popleft()

            for nei in adj[node]:
                in_degree[nei] -= 1

                if in_degree[nei] == 0:
                    queue.append(nei)

        
        for value in in_degree.values():
            if value != 0:
                return False

        return True

                

        
       
